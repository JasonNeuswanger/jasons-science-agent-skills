#!/usr/bin/env python3
"""List sentences worth a second look under the anti-pattern catalogue. Candidates, not verdicts:
each line is a place to read again, and most will turn out to be fine.

Usage: prose_candidates.py FILE [FILE ...] [--only TAG,TAG]
Reads plain text, Markdown, or HTML (tags are stripped; line numbers are kept).
Tags: opener (introductory clause or phrase with no comma), serial (list with no comma before its
last item), bare (numeral or quantifier with no noun after it), nofn ("four of four"), image
(verbs that bring a physical picture), dash (em dash), long (over 40 words), run (a paragraph with
three or more semicolons, which may be a list)."""
import re, sys, collections

OPEN = r"(After|Before|When|Whenever|Where|Wherever|While|If|Although|Though|Because|Since|Once|Until|Unless|As|In|On|At|For|With|Without|Under|Over|Among|Across|By|From|During|Within|Between|Against|Through|Throughout|Given|Despite|Beyond|Above|Below|Measured|Compared|Taken|Seen|Read)\b"
BARE = r"\b(one|two|three|four|five|six|both|each|either|neither|another|the other|the former|the latter|the rest|\d{1,4})(?=[,.;:)]|\s+(?:and|but|or|so|while|where|which|as)\b)"
IMAGE = r"\b(reach(?:es|ed|ing)?|sits?|sat|sitting|lands?|landed|leans?|leaned|leaning|rests? on|rested on|stands? against|stood against|points? to|pointed to|carr(?:y|ies|ied) (?:more|less|the|no) weight|drives?|drove|driven)\b"
TAGS = ["opener", "serial", "bare", "nofn", "image", "dash", "long", "run"]

def sentences(line):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(\[])", line) if x.strip()]

def check(sent):
    out = []; words = sent.split(); core = re.sub(r"^[-*>#|\d.\s]+", "", sent)
    if re.match(OPEN, core) and len(words) >= 9 and "," not in " ".join(core.split()[:14]) and ":" not in core[:60]: out.append("opener")
    if re.search(r"\w, (?:[^,;:.()]+, )*[^,;:.()]{2,60}\s(?:and|or)\s", sent) and not re.search(r",\s(?:and|or)\s", sent) and sent.count(",") >= 1 and re.search(r"\w, \w[^,;:.()]{1,60}\s(?:and|or)\s\w", sent): out.append("serial")
    m = re.search(BARE, core, re.I)
    if m and not re.search(r"(?:of|to|by|±|than|about|at|is|was|figure|table|section|page|item|step|version)\s+$", core[:m.start()], re.I) and not re.search(r"[\d.,]$", core[:m.start()]): out.append("bare")
    if re.search(r"\b(\w+) of \1\b", core, re.I): out.append("nofn")
    if re.search(IMAGE, core, re.I): out.append("image")
    if "—" in sent: out.append("dash")
    if len(words) > 40: out.append("long")
    return out

def main(argv):
    only = None; files = []
    it = iter(argv)
    for a in it:
        if a == "--only": only = set(next(it).split(","))
        else: files.append(a)
    if not files: print(__doc__); return 2
    counts = collections.Counter()
    for f in files:
        for no, raw in enumerate(open(f, encoding="utf-8"), 1):
            line = re.sub(r"<(script|style)\b.*?</\1>", " ", raw, flags=re.S); line = re.sub(r"<[^>]+>", " ", line); line = re.sub(r"\s+", " ", line).strip()
            if not line or line.startswith("|"): continue
            if line.count(";") >= 3 and (only is None or "run" in only): counts["run"] += 1; print(f"{f}:{no}: [run] {line[:160]}")
            for s in sentences(line):
                for t in check(s):
                    if only is None or t in only: counts[t] += 1; print(f"{f}:{no}: [{t}] {s[:200]}")
    print("\ncandidates:", ", ".join(f"{t} {counts[t]}" for t in TAGS if counts[t]) or "none")
    return 0

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
