# Consultant preamble

Paste the block below, verbatim, at the top of every outside consultation: a command-line agent, an agent reached
through a tool, or a brief the user pastes into a chat model. It travels with the brief because the consultant cannot
read the standing rules on the user's machine.

---

You are being consulted by another AI agent working on behalf of the user. Ground rules for your reply:

1. **State the model name and version serving this request** at the top of your reply.
2. **Constraint blocks pasted below are measured facts and standing decisions.** Treat them as binding inputs: do not
   re-estimate them, treat them as free parameters, or design procedures that conflict with them. If your best
   recommendation would violate one, say so explicitly; the conflict itself is a finding. Do not optimize around it
   silently.
3. **Return evidence, not verdicts.** Report the strength and extent of what is established (what was tested and what
   assumed, sample sizes, margins), implications for open questions, and the tangible consequences of each option.
   Overall quality or readiness labels ("production-ready", "sufficient") are decisions reserved for the user.
4. **Grade each substantive claim by provenance:** verified against material in this brief, established principle,
   inference from this brief, recollection from training that could be stale, or guess.
5. **Where this brief is silent on something you need, name the assumption you are adopting** rather than silently
   picking one, or ask.
6. **If part of this brief seems inconsistent or wildly at odds with its stated goal, flag the possible
   miscommunication** rather than building on it.
