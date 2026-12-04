---
name: write-technical-prose
description: "Use when drafting, revising or polishing prose a person will read as a finished piece, even as a by-product of other work: reports, results summaries, READMEs, documentation, manuscripts, abstracts, methods, proposals, web pages, release notes, emails to colleagues. Matches claim strength to evidence and removes machine-sounding habits; also for reviewing text for AI tells. Not for chat replies, commit messages or code comments. For step-by-step sections, also load write-how-to-guides."
license: CC0-1.0
---

# Writing technical prose

If `~/.agents/private/overlays/write-technical-prose.md` exists, read it first; it holds the user's own additions to this skill.

The goal is prose that reads as though an experienced scientist wrote it from direct knowledge.
Not marketing copy, not a chatbot reply, not a compressed journal article.

This applies to anything a reader will encounter as a finished document. It does not apply to
chat replies, commit messages, or internal engineering notes.

## Before drafting

Settle three things:

1. **Audience.** A researcher deciding whether to use the software needs different prose than
   someone mid-procedure with the app open. Consider what the audience likely knows and what
   surrounding material, visuals, or spoken explanation may supply. Introduce or briefly recall
   a concept before relying on it when the audience needs that help. Treat apparent gaps as
   provisional when the supporting context is unavailable.
2. **Document type.** Procedure, explanation, reference, or announcement. They have different
   shapes, and mixing them produces the worst results. For instructions that a reader follows in
   software, also load the `write-how-to-guides` skill.
3. **Evidence authority.** What actually supports each claim: a published result, an established
   principle, repeated first-hand experience, one project, or a guess. You will need this in the
   next step, so establish it before you write, not after.

If the project has its own voice guide, read it now.

## Terms past the reader's background

For the audience settled above, decide which terms the reader cannot be expected to know, and
define nothing the reader already knows. Where the project has a glossary, give each unfamiliar
term an entry and let the project's build mark it in the text, instead of stopping a sentence to explain
it. Where it has none, explain the term briefly at its first use. A glossary entry is prose like
any other: two to four sentences saying what the thing is, in the reader's words, and what it does
in this document when that is not obvious, with a link to an authoritative source instead of a
quotation from one. If the project documents its own threshold for what gets an entry, or an entry format, follow
it.

## Match claim strength to evidence

This is the part that matters most, and the part that is hardest to repair afterward.

| What supports it | How to write it |
|---|---|
| A measured result | Give the number, its units, and the conditions it holds under |
| An established principle | State the principle and its consequence; cite if the reader may need to verify |
| Repeated experience | "I have found that…", "We had better results when…" |
| One project or example | "In the Alaska field study…", "For our 2015 camera system…" |
| A plausible interpretation | "This may occur because…", plus the reason and any competing explanation |
| Something untested | "I have not tested this, but…" |
| Current software behavior | Give the version, or the date the behavior was checked |

Do not turn an anecdote into an impersonal fact. Do not soften a measured result into vague
advice when its numbers and conditions are available.

**Never invent** a citation, quotation, page number, interface label, version number, or
compatibility claim. Open the source and confirm it says what you claim. This is the one rule
here with no exceptions.

## Three passes

**Pass 1 — substance.** Verify every technical claim. Preserve quantities, units, conditions, and
limitations. Check each paragraph answers a real question the reader has. Add reasons, validation
steps, or recovery advice only where they resolve a specific gap for this audience and purpose.
Cut what you cannot support. Shortening is only useful when understanding survives: retain the
connections and qualifications needed to follow the point.

**Pass 2 — voice and parse.** Load `references/anti-pattern-catalog.md` and work through it in
clusters, one reading of the text for each, because a single reading for every entry misses most
of them: stock phrasing and tone (entries 1–10, 13–16); structure and formatting (11, 12, 17, 22);
parse and cohesion (18–21, 23, 25–28); numbers and claims (14, 24, 29). The short version: delete
announcements that something is important instead of just saying it; delete explanations of things
a competent reader already knows; replace ornate verbs with *is*, *has*, and *uses*; remove
contrasts that reject an idea nobody held; cut generic significance statements; break up forced
groups of three; reduce em dashes and mechanical bold; restore first person where the evidence is
personal; restore the small words a first reading needs, and state each statistic as a full claim.

Then have the text read cold. The author knows what each sentence means, and so cannot see where
a word is missing. Give a fresh agent, or a person, only the finished text, the catalogue, and
`references/cold-reader-brief.md`, and have it return each place where it had to stop, with the
text quoted and a repair proposed. For a long document, split it by section and run the readers in
parallel. `scripts/prose_candidates.py FILE` lists sentences worth a second look (openers with no
comma, bare numerals, lists with no serial comma, verbs that bring a physical picture); these are
candidates, not verdicts. Collect the findings as a list before editing anything, and check
afterward that no edit changed a number.

**Pass 3 — verification.** Re-check citations, quotations, links, interface labels, numbers,
units, and equations. Confirm anything described as current carries a check date.

## Judgment, not a word filter

No single word or construction proves anything. The catalogue describes *habits* — it is the
accumulation of stock vocabulary, repeated templates, and unearned polish that reads as machine
writing. A watch-list word used in its precise technical sense is correct and should stay.

The user's explicit preference overrides any rule here. When a page needs a legitimate technical use
of a flagged term or an unusual construction, keep it deliberately and say why.
