---
name: consult-external-models
description: Use before asking a different AI model or an outside agent for a second opinion, review, design critique, debugging help or independent analysis, whether through a command-line tool or a brief the user will paste into a chat model. Standardizes what goes into the brief, what the consultant must report, and how to verify what comes back. Not for routine subagents in the same session.
license: CC0-1.0
---

If `~/.agents/private/overlays/consult-external-models.md` exists, read it first; it holds the user's own additions to this skill.

# Consulting external models

An outside consultant is an independent second opinion: a different model, different training, no stake in what you
have already concluded. That is its value. But it starts blind. The usual failure is a standing constraint that never
made it into the brief and comes back inside a confident recommendation that violates it.

## What each kind of consultant can and cannot see

**None of them see** this conversation, your reasoning, the files you have read, what the user told you, earlier
consultations, or your memory. Everything else arrives in the brief you write.

- **A command-line agent run on the user's machine** (for example Codex or another vendor's agent CLI) can read files
  if you give it a working directory and point it at them. It may load its own instruction files from its home
  folder or the working tree, but do not count on them: check what it loads, and paste anything that matters. Its
  own memory is separate from yours.
- **An agent reached through a tool or MCP server** may load no instruction files at all, and may not read the
  filesystem the way you expect. Test with a harmless question before relying on either; until then, assume it sees
  only the prompt.
- **A chat model the user pastes a brief into** sees nothing but the brief. There is no filesystem to point at, so
  paste every excerpt, number and constraint it needs, and write each section so the user can follow what they are
  carrying.

## Every consultation, in order

1. **Open with `references/consult-preamble.md`, pasted verbatim.** It sets the consultant's obligations: state its
   model, treat pasted constraints as binding, return evidence rather than verdicts, grade claims by provenance, name
   assumptions, and flag conflicts instead of optimizing around them.
2. **Paste the constraint blocks the project's guide names** whenever the question touches them: measured facts,
   physical invariants, standing decisions. A recommendation from a consultant who was not shown a constraint is void
   where it conflicts with it.
3. **Write the briefing packet:**
   - role and stakes;
   - vocabulary, with absolute paths (the consultant will otherwise guess);
   - the situation, including what you already know, so it does not re-derive facts you have;
   - files to read (for consultants that can read files) or pasted content (for chat models);
   - the specific questions, numbered, each answerable on its own;
   - an explicit invitation to disagree, and what would change your mind.
4. **Re-read the brief against the constraints the consultant cannot see, then send.** A well-argued plan built on a
   data source the brief never ruled out is the typical result of skipping this step.
5. **State the output you want** ("concrete and terse", "rank by value", "cite file and line") and whether it may
   write files. Default: read-only, advise only. Grant writes only when the task genuinely needs them, and say where.

For a command-line agent, write the packet to a file and pass the file, rather than a long quoted argument; ask for
the reply in a file too. Ask for the strongest model and reasoning level the tool offers, by name; a default or an
outdated model name can silently give you a weaker model. Keep the consultant's own base instructions intact: framing
goes in the packet.

## Verifying what comes back

Do not relay findings as established fact. Consultants are confident, specific and sometimes wrong, and specific
claims are exactly the ones that mislead when wrong.

- **Check every concrete, checkable claim** against the source: numbers, file paths, line numbers, file contents,
  whether a behaviour actually occurs.
- **Confirm the reply states its serving model.** Report it, or say it is unverified.
- **Separate what you verified from what you are relaying unchecked**, and label each in your report.
- **Cheaper and faster models fabricate provenance.** They will grade a number "verified" that was never sent to them,
  or cite a file and line that does not exist, and their stated reasons can be wrong even when the conclusion is
  right. Treat every factual claim from any consultant as a lead to check, judge its arguments on their merits, and
  give its provenance labels no weight. When one claim proves fabricated, treat the rest of that conversation's
  factual claims as unverified, keep only what you reproduced yourself, and start a fresh session if you consult again.
  None of this argues against consulting such models: they sometimes surface an insight nothing else did. Budget for
  the checking before you send.
- **Where you disagree, say so and give your reasoning.** The user wants your synthesis, not a transcript.
- **Independent agreement from a blind second opinion is real evidence;** say so when it happens.
- **A consultant's output is an opinion, never authority over the user's intent** or a standing constraint. A
  recommendation that seems wildly off usually means the brief miscommunicated what the user wants. Check the brief,
  and check with the user, before acting on it or discarding it.
