#!/usr/bin/env python3
"""Plan or apply a local Zotero PDF import. No browser access or source deletion."""
import argparse
import hashlib
import os
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = 'http://127.0.0.1:23119'
# Location of the saved local-API authorization (fields server_id and key). Override with the
# ZOTERO_LOCAL_AUTH_FILE environment variable; see references/zotero-import.md.
AUTH = Path(os.environ.get('ZOTERO_LOCAL_AUTH_FILE') or Path.home() / '.config/zotero-local-api/local-auth.json').expanduser()


def emit(value):
    print(json.dumps(value, ensure_ascii=False), flush=True)


def normalized_doi(value):
    value = re.sub(r'^doi:\s*', '', value.strip(), flags=re.I)
    url = urllib.parse.urlsplit(value)
    if url.scheme.lower() in ('http', 'https') and url.netloc.lower() in ('doi.org', 'dx.doi.org'):
        value = urllib.parse.unquote(url.path.lstrip('/'))
    return value.lower()


def normalized_title(value):
    return ' '.join(value.casefold().split()).rstrip('.')


def key(value):
    if not re.fullmatch(r'[A-Z0-9]{8}', value):
        raise ValueError('Expected an eight-character Zotero item or collection key')
    return value


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class ZoteroError(RuntimeError):
    def __init__(self, method, status):
        self.status = status
        super().__init__(f'Zotero {method} failed with HTTP {status}; inspect any reported item keys before retrying')


class Client:
    def __init__(self, library):
        self.root = '/api/' + library
        if not AUTH.is_file():
            raise ValueError('No saved Zotero local authorization; see references/zotero-import.md')
        # POSIX permission bits are meaningful only outside Windows, where access is set by ACLs.
        if os.name != 'nt' and AUTH.stat().st_mode & 0o077:
            raise ValueError('Zotero credential file must be private (permissions 0600) before use')
        self.auth = json.loads(AUTH.read_text())
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
        with self.opener.open(BASE + '/api/', timeout=20) as response:
            if response.headers.get('Zotero-Server-ID') != self.auth['server_id']:
                raise ValueError('Saved Zotero authorization belongs to a different server; reauthorize')

    def request(self, route, method='GET', data=None, form=False, headers=None):
        url = route if route.startswith('http') else BASE + self.root + route
        parsed = urllib.parse.urlsplit(url)
        if (parsed.scheme, parsed.netloc) != ('http', '127.0.0.1:23119'):
            raise ValueError('Refusing a request outside the authorized local Zotero origin')
        h = {'Zotero-Server-ID': self.auth['server_id']}
        if method != 'GET':
            h['Zotero-API-Key'] = self.auth['key']
        if form:
            data = urllib.parse.urlencode(data, quote_via=urllib.parse.quote).encode()
            h['Content-Type'] = 'application/x-www-form-urlencoded'
        elif isinstance(data, bytes):
            h['Content-Type'] = 'application/octet-stream'
        elif data is not None:
            data = json.dumps(data).encode()
            h['Content-Type'] = 'application/json'
        h.update(headers or {})
        try:
            with self.opener.open(urllib.request.Request(url, data=data, headers=h, method=method), timeout=60) as r:
                raw = r.read()
        except urllib.error.HTTPError as exc:
            # Do not include response bodies, headers, or upload URLs in diagnostics.
            raise ZoteroError(method, exc.code) from None
        if not raw:
            return None
        try:
            return json.loads(raw)
        except ValueError:
            return raw.decode()

    def all(self, route):
        result = []
        for start in range(0, 1000000, 100):
            join = '&' if '?' in route else '?'
            page = self.request(f'{route}{join}limit=100&start={start}')
            result.extend(page)
            if len(page) < 100:
                return result
        raise ValueError('Library pagination did not finish')

    def create(self, data):
        result = self.request('/items', 'POST', [data])
        if result.get('failed') or '0' not in result.get('successful', {}):
            raise RuntimeError('Zotero did not confirm item creation; inspect the library before retrying')
        return result['successful']['0']

    def stored_file(self, attachment):
        d = attachment['data']
        try:
            url = self.request('/items/' + key(attachment['key']) + '/file/view/url')
        except ZoteroError as exc:
            if exc.status == 404 and not d.get('md5'):
                return None
            raise
        parsed = urllib.parse.urlsplit(url)
        if parsed.scheme != 'file' or parsed.netloc not in ('', 'localhost'):
            raise ValueError('Expected Zotero to return a local attachment path')
        path = Path(urllib.request.url2pathname(parsed.path))  # handles Windows drive letters
        if not path.is_file():
            raise ValueError('A recorded attachment is not locally available; download it in Zotero before comparing')
        return path


def select_parent(client, metadata, selected_key=None):
    doi = normalized_doi(metadata.get('DOI', ''))
    title = normalized_title(metadata['title'])
    if selected_key:
        item = client.request('/items/' + key(selected_key))
        d = item['data']
        existing_doi = normalized_doi(d.get('DOI', ''))
        if d.get('itemType') != 'journalArticle' or (doi and existing_doi and doi != existing_doi):
            raise ValueError('Selected item does not match the requested article DOI/type')
        if not (doi and doi == existing_doi) and normalized_title(d.get('title', '')) != title:
            raise ValueError('Selected item does not match the requested article title')
        return item
    # Scan local metadata rather than depending on the search index including the DOI field.
    items = client.all('/items/top')
    by_doi = [x for x in items if doi and normalized_doi(x['data'].get('DOI', '')) == doi]
    by_title = [x for x in items if x['data'].get('itemType') == 'journalArticle'
                and normalized_title(x['data'].get('title', '')) == title]
    candidates = {x['key']: x for x in by_doi + by_title}
    if len(candidates) > 1:
        raise ValueError('Multiple matching records: ' + ', '.join(candidates) + '; inspect and select --item-key')
    if not candidates:
        return None
    item = next(iter(candidates.values()))
    d = item['data']
    existing_doi = normalized_doi(d.get('DOI', ''))
    if d.get('itemType') != 'journalArticle' or (doi and existing_doi and doi != existing_doi):
        raise ValueError('Matching title has a conflicting DOI/type; inspect metadata before importing')
    return item


def import_pdf(client, args):
    from pypdf import PdfReader
    source = Path(args.pdf).expanduser().resolve(strict=True)
    blob = source.read_bytes()
    if not blob.startswith(b'%PDF-'):
        raise ValueError('Input is not a PDF; a download may have returned an HTML sign-in page')
    reader = PdfReader(source)
    if not reader.pages:
        raise ValueError('PDF contains no pages')
    metadata = json.loads(Path(args.metadata).expanduser().read_text())
    if metadata.get('itemType') != 'journalArticle' or not metadata.get('title') or not metadata.get('creators'):
        raise ValueError('Metadata must contain journalArticle itemType, title, and creators')
    if metadata.get('DOI'):
        metadata['DOI'] = normalized_doi(metadata['DOI'])
        if not re.fullmatch(r'10\.\d{4,9}/\S+', metadata['DOI']):
            raise ValueError('Supply a canonical DOI without internal whitespace, or correct the citation metadata')
    for field in ('key', 'version', 'dateAdded', 'dateModified', 'collections', 'parentItem'):
        metadata.pop(field, None)
    collection = client.request('/collections/' + key(args.collection))
    parent = select_parent(client, metadata, args.item_key)
    digest = hashlib.sha256(blob).hexdigest()
    doi = normalized_doi(metadata.get('DOI', ''))
    pdf_text = ''.join((p.extract_text() or '') for p in reader.pages[:2])
    doi_in_text = doi in re.sub(r'\s+', '', pdf_text).lower() if doi else None
    children = client.all('/items/' + parent['key'] + '/children') if parent else []
    same, empty = [], []
    for child in children:
        d = child['data']
        if d.get('itemType') != 'attachment' or d.get('linkMode') not in ('imported_file', 'imported_url'):
            continue
        if d.get('contentType') != 'application/pdf':
            continue
        stored = client.stored_file(child)
        if stored and hashlib.sha256(stored.read_bytes()).hexdigest() == digest:
            same.append((child, stored))
        elif not stored and d.get('filename') == source.name:
            empty.append(child)
    if not same and len(empty) > 1:
        raise ValueError('Multiple empty attachments match the filename; inspect before retrying')
    plan = {'mode': 'apply' if args.apply else 'plan', 'title': metadata['title'],
            'collection': collection['data']['name'], 'collection_key': args.collection,
            'parent': parent['key'] if parent else None, 'parent_action': 'reuse' if parent else 'create',
            'attachment_action': 'reuse_identical' if same else ('finish_empty' if empty else 'create'),
            'pages': len(reader.pages), 'bytes': len(blob), 'sha256': digest, 'doi_in_text': doi_in_text}
    emit(plan)
    if not args.apply:
        return plan
    if not parent:
        metadata['collections'] = [args.collection]
        parent = client.create(metadata)
        emit({'created_article': parent['key']})
    else:
        # Fresh version prevents concurrent changes being silently overwritten.
        parent = client.request('/items/' + parent['key'])
        memberships = parent['data'].get('collections', [])
        if args.collection not in memberships:
            client.request('/items/' + parent['key'], 'PATCH', {'collections': memberships + [args.collection]},
                           headers={'If-Unmodified-Since-Version': str(parent['version'])})
    if same:
        attachment, stored = same[0]
    else:
        attachment = empty[0] if empty else client.create({
            'itemType': 'attachment', 'parentItem': parent['key'], 'linkMode': 'imported_file',
            'title': 'PDF', 'contentType': 'application/pdf', 'filename': source.name})
        emit({'attachment_to_upload': attachment['key'], 'parent': parent['key']})
        route = '/items/' + attachment['key'] + '/file'
        match = {'If-None-Match': '*'}
        upload = client.request(route, 'POST', {
            'md5': hashlib.md5(blob).hexdigest(), 'filename': source.name, 'filesize': len(blob),
            'mtime': int(source.stat().st_mtime * 1000), 'contentType': 'application/pdf'}, form=True, headers=match)
        if not upload.get('exists'):
            client.request(upload['url'], 'POST', blob)
            client.request(route, 'POST', {'upload': upload['uploadKey']}, form=True, headers=match)
        attachment = client.request('/items/' + attachment['key'])
        stored = client.stored_file(attachment)
    final_parent = client.request('/items/' + parent['key'])
    if args.collection not in final_parent['data'].get('collections', []):
        raise ValueError('Final collection membership was not verified')
    if not stored or hashlib.sha256(stored.read_bytes()).hexdigest() != digest:
        raise ValueError('Stored PDF did not match the source bytes')
    result = {'attachment_bytes_verified': True, 'parent': parent['key'], 'attachment': attachment['key'],
              'stored_path': str(stored), 'sha256': digest, 'pages': len(reader.pages), 'source_retained': True}
    emit(result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', default='users/0', help='users/0 or groups/NUMERIC_ID')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('status')
    commands.add_parser('collections')
    imp = commands.add_parser('import-pdf')
    imp.add_argument('--pdf', required=True)
    imp.add_argument('--metadata', required=True)
    imp.add_argument('--collection', required=True)
    imp.add_argument('--item-key')
    imp.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if not re.fullmatch(r'users/0|groups/[1-9][0-9]*', args.library):
        parser.error('library must be users/0 or groups/NUMERIC_ID')
    client = Client(args.library)
    if args.command == 'status':
        client.request('/items?limit=1')
        emit({'connected': True, 'server_identity_verified': True, 'library': args.library})
    elif args.command == 'collections':
        rows = client.all('/collections')
        by_key = {x['key']: x['data'] for x in rows}
        for row in rows:
            names, data = [], row['data']
            while data:
                names.insert(0, data['name'])
                data = by_key.get(data.get('parentCollection'))
            emit({'key': row['key'], 'path': '/'.join(names)})
    else:
        import_pdf(client, args)


if __name__ == '__main__':
    try:
        main()
    except ImportError:
        sys.exit('Use a Python runtime with pypdf installed (pip install pypdf)')
    except (OSError, ValueError, RuntimeError, KeyError) as error:
        # URLError messages omit credentials; HTTP errors were sanitized inside Client.
        sys.exit(str(error))
