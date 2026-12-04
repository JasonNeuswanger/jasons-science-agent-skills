"""Offline behavioral checks; never contacts Zotero or reads stored credentials."""
import contextlib
import copy
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit

from pypdf import PdfWriter
import zotero_pdf as z


class FakeZotero:
    def __init__(self, directory):
        self.directory = directory
        self.items, self.writes, self.paths = {}, [], {}
        self.fail_upload = False

    def all(self, route):
        if route == '/items/top':
            return copy.deepcopy([x for x in self.items.values() if not x['data'].get('parentItem')])
        parent = route.split('/')[2]
        return copy.deepcopy([x for x in self.items.values() if x['data'].get('parentItem') == parent])

    def create(self, data):
        item_key = f'{len(self.items) + 1:08d}'
        item = {'key': item_key, 'version': 1, 'data': copy.deepcopy(data)}
        self.items[item_key] = item
        self.writes.append(('create', item_key))
        return copy.deepcopy(item)

    def stored_file(self, attachment):
        return self.paths.get(attachment['key'])

    def request(self, route, method='GET', data=None, form=False, headers=None):
        if method != 'GET':
            self.writes.append((method, route))
        if route.startswith('/collections/'):
            return {'key': route.split('/')[-1], 'data': {'name': 'Requested collection'}}
        if route.startswith(z.BASE):
            if self.fail_upload:
                raise RuntimeError('Simulated interrupted upload')
            self.uploaded = data
            return None
        item_key = route.split('/')[2]
        item = self.items[item_key]
        if route.endswith('/file'):
            if 'upload' in data:
                path = self.directory / self.form['filename']
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(self.uploaded)
                item['data']['md5'] = hashlib.md5(self.uploaded).hexdigest()
                self.paths[item_key] = path
                return None
            self.form = data
            return {'url': z.BASE + '/api/local/uploads/test', 'uploadKey': 'test'}
        if method == 'PATCH':
            assert headers['If-Unmodified-Since-Version'] == str(item['version'])
            item['data'].update(data)
            item['version'] += 1
            return None
        return copy.deepcopy(item)


class ImportChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.source = root / 'Source article AGENT.pdf'
        writer = PdfWriter()
        writer.add_blank_page(width=100, height=100)
        writer.write(self.source)
        self.metadata = {'itemType': 'journalArticle', 'title': 'Test article', 'DOI': '10.1234/test',
                         'creators': [{'creatorType': 'author', 'name': 'Test author'}]}
        record = root / 'record.json'
        record.write_text(json.dumps(self.metadata))
        self.args = SimpleNamespace(pdf=str(self.source), metadata=str(record),
                                    collection='TARGET01', item_key=None, apply=True)
        self.client = FakeZotero(root / 'stored')

    def tearDown(self):
        self.tmp.cleanup()

    def run_import(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return z.import_pdf(self.client, self.args)

    def test_create_then_rerun_reuses_article_and_bytes(self):
        first = self.run_import()
        writes = len(self.client.writes)
        again = self.run_import()
        self.assertEqual(first['attachment'], again['attachment'])
        self.assertEqual(len(self.client.writes), writes)
        self.assertEqual(Path(first['stored_path']).read_bytes(), self.source.read_bytes())
        self.assertTrue(self.source.exists())

    def test_dry_run_and_preserved_collection_memberships(self):
        parent = self.client.create({**self.metadata, 'collections': ['ORIGINAL'], 'extra': 'Keep this'})
        self.args.apply = False
        writes = len(self.client.writes)
        self.run_import()
        self.assertEqual(len(self.client.writes), writes)
        self.args.apply = True
        self.run_import()
        data = self.client.items[parent['key']]['data']
        self.assertEqual(data['collections'], ['ORIGINAL', 'TARGET01'])
        self.assertEqual(data['extra'], 'Keep this')

    def test_interruption_reuses_empty_attachment(self):
        self.client.fail_upload = True
        with self.assertRaises(RuntimeError):
            self.run_import()
        keys = set(self.client.items)
        self.client.fail_upload = False
        result = self.run_import()
        self.assertTrue(result['attachment_bytes_verified'])
        self.assertEqual(set(self.client.items), keys)

    def test_conflicting_records_stop_without_writes(self):
        self.client.create(self.metadata)
        self.client.create({**self.metadata, 'DOI': '10.1234/different'})
        writes = len(self.client.writes)
        with self.assertRaisesRegex(ValueError, 'Multiple matching'):
            self.run_import()
        self.assertEqual(len(self.client.writes), writes)

    def test_html_disguised_as_pdf_stops_before_writes(self):
        self.source.write_text('<html>Login</html>')
        with self.assertRaisesRegex(ValueError, 'not a PDF'):
            self.run_import()
        self.assertEqual(self.client.writes, [])

    def test_origin_restriction_and_filename_encoding(self):
        client = object.__new__(z.Client)
        client.root = '/api/users/0'
        client.auth = {'server_id': 'FAKE_ID', 'key': 'FAKE_KEY'}
        captured = []

        class Recorder:
            def open(self, req, timeout):
                captured.append(req)
                return io.BytesIO(b'{}')

        client.opener = Recorder()
        with self.assertRaisesRegex(ValueError, 'outside'):
            client.request('https://example.org/upload', 'POST', b'file')
        self.assertEqual(captured, [])
        client.request('/items/00000001/file', 'POST', {'filename': 'A B+é.pdf'}, form=True)
        self.assertIn(b'A%20B%2B%C3%A9.pdf', captured[0].data)
        self.assertEqual(urlsplit(captured[0].full_url).netloc, '127.0.0.1:23119')

    def test_doi_url_query_is_not_part_of_identifier(self):
        self.assertEqual(z.normalized_doi('https://doi.org/10.1234/TEST?source=library#top'), '10.1234/test')

    def test_missing_checksum_does_not_mean_empty_file(self):
        client = object.__new__(z.Client)
        client.request = lambda route: self.source.as_uri()
        attachment = {'key': '00000001', 'data': {}}
        self.assertEqual(client.stored_file(attachment), self.source)


if __name__ == '__main__':
    unittest.main()
