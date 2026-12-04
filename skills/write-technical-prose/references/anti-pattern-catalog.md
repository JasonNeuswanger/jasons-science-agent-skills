# AI-writing anti-patterns — working catalogue

Each entry gives the symptom, when it is genuinely a problem, and the repair. **No single item
proves AI authorship.** Judge by accumulation.

---

## 1. Restricted expressions

Stock phrases and common filler. Do not publish these except when quoting them.

"load-bearing" (metaphorical) · "ground this in the source material" · "smoke test" · "let me be
precise" · "I must be clear" · "smoking gun" · "it is worth noting/explaining that" · "it is
important to note that" · "it bears mentioning" · "needless to say" · "the key takeaway is" ·
"let us unpack" · "let us delve into" · "in today's fast-paced world" · "in the ever-evolving
landscape"

**Em dashes:** use one only for a specific syntactic purpose, not as default punctuation for an
aside, contrast, or dramatic pause. A typical page should have none or very few. Prefer a period,
comma, colon, semicolon, or parentheses.

**Commas:** where a comma is optional, put it in. Use one after an introductory clause or phrase
("Where the two sensors overlap, they agree."), before the conjunction that joins two main
clauses, and before the final *and* or *or* in a list of three or more (the serial comma).

## 2. Announcing instead of saying

Symptom: stage directions telling the reader something important is coming. "It should be
emphasized that…", "Importantly,", "Crucially,", "Notably,", "Interestingly,", "To be clear,",
"To be precise,", "It is useful to remember that…", "The important point here is…", "This
section will explain…"

**Repair:** delete the announcement and begin with the information. Keep a signal word only when
it marks a real logical relationship — "therefore" before an actual consequence.

**Proclaiming honesty is a special case.** "To be honest," "honestly," "in all honesty," "I'll be
honest," "candidly," "if I'm being honest" — flagging one statement as honest implies the others
weren't, which undercuts the trust the phrase is reaching for. Be honest; just don't label it as
such. If the content is a genuine admission — a mistake, a limitation, an unwelcome result — say
that directly. Otherwise state the fact and move on.

## 3. Explaining the obvious

Symptom: telling readers to replace bracketed placeholders, adapt a template, report only what
they did, or omit what does not apply.

**When it is fine:** the format could genuinely be misread, an exception is easy to miss, or the
obvious reading causes a technical error.

**Repair test:** if deleting the sentence would not change what a competent reader does, delete it.

## 4. Artificial contrast and negative parallelism

Symptom: "It is not X; it is Y." · "This is not just X. It is Y." · "Not merely X, but Y." ·
"More than just X…" · "No X, no Y, just Z." · "The goal is X, not Y." · "X rather than Y" when
X and Y were never real alternatives · a paragraph that keeps defining its subject by what it is
not.

The single most-cited tell in current AI prose.

**When it is fine:** all three must hold — a reader could reasonably hold the rejected view,
rejecting it prevents a real error, and the contrast is the clearest way to say it.

**Repair:** state the positive claim directly.

## 5. Inflated importance and promotion

Symptom: pivotal, vital, crucial, transformative, groundbreaking, game-changing, revolutionary,
cutting-edge, powerful, seamless, sophisticated, elegant, comprehensive, holistic, multifaceted;
"robust" without naming the form of robustness; "plays a key role", "sets the stage for", "marks a
significant shift", "serves as a testament to", "opens the door to", "holds promise for", "has
far-reaching implications", "reflects a broader trend", "in the wider landscape".

**Repair:** name the property that matters. Not "a robust workflow" but "the checks that catch a
bad calibration". Not "a powerful feature" but what it lets the user measure.

## 6. Stock vocabulary

Corpus studies found these overrepresented in LLM-assisted scientific writing: forms of *delve*,
*underscore*, *showcase*, *intricate*, *surpass*, *boast*, *garner*, *realm*, *align*,
*advancement*, *groundbreaking*.

Also avoid unless nothing plainer works: unpack; explore (when you mean examine or test);
intricacies; nuanced; multifaceted; spotlight, highlight and emphasize (when show or demonstrate
is accurate);
realm and landscape as metaphors; tapestry; interplay (when you can name the relationship);
navigate (for understanding); leverage and utilize (for use); foster and facilitate (for help,
allow, cause); elevate; unlock; reimagine; vibrant; dynamic; rich (as praise); compelling;
seamless; ecosystem
outside biology; journey for a procedure.

**Technical uses stay.** "Robust regression", "significant", and "ecosystem" have precise meanings.

## 7. Avoiding simple verbs

Symptom: "serves as", "stands as", "features", "boasts", "offers" where *is*, *has*, or *uses*
is accurate. Also "the term refers to…" when the sentence defines the thing, not the term.

**Repair:** "The app is a field-data entry tool." "The calibration frame has two parallel
faces." "The procedure uses two synchronized cameras."

## 8. Analytical add-ons

Symptom: an abstract significance claim bolted onto a concrete fact. Sentences ending
", highlighting the importance of…", ", underscoring the need for…", ", ensuring a reliable
workflow." Or "These findings emphasize the crucial role of…", "This provides valuable insight
into…"

**Repair:** if the consequence is real, state it specifically in its own sentence. If it only
restates that the fact matters, delete it.

## 9. Vague attribution

Symptom: "Experts agree…", "Researchers say…", "Studies have shown…" with no study named,
"Observers have noted…", "Industry reports indicate…", "It is widely believed…", "Some critics
argue…"

**Repair:** name and cite, use first person for your own experience, or remove the claim.

## 10. Formulaic openings and endings

Symptom: "In the world of…", "When it comes to…", "At its core…", "As technology continues to
evolve…", "Whether you are a beginner or an expert…", "From fieldwork to the laboratory…". And
canned closings: "In conclusion", "Ultimately", "All in all", "Moving forward", "The future holds
promise…", a final paragraph restating the introduction.

**Repair:** start with the subject or action. End when the explanation is done. A concrete next
step beats a ceremonial conclusion.

## 11. Forced structure

Symptom: repeated groups of exactly three; three-part lists implying false completeness;
consecutive paragraphs sharing one sentence pattern; a question followed by a dramatic answer
("The result?"); fragments for emphasis; one-sentence summaries of what the reader just read;
every section closing on a broad lesson; an
intro-three-points-conclusion shape imposed on a short topic.

**Repair:** use the number of steps the subject actually has. Seven real steps means seven steps.

## 12. Formatting that misstates the structure

Symptom, too much: bold in nearly every paragraph; a takeaway box after every section; lists where
every item opens with a bold mini-heading and colon; headings over one or two sentences; decorative
emoji in technical instructions; tables holding ordinary prose.

**Repair:** bold a control label, a short warning, or a term the eye needs to find. Not mechanical
emphasis.

Symptom, too little: a run of parallel items packed into one paragraph, each a fragment ending in
a period or a clause between semicolons, so that the reader has to find where each item starts.
Also blocks set side by side that look like the columns of one table although their rows do not
correspond.

**Repair:** decide by format and audience. A scientific paper keeps the run as prose and gives
it a frame: a stated count, parallel grammar, and markers such as *first* and *second*. An internal
explainer, a report for a colleague, documentation, or a web page usually reads better with a
bulleted list. Where a project sets its own rule for this, follow it. Give independent blocks a
visible boundary and their own headings.

## 13. Synonym cycling and adjective stacking

Symptom: alternating "calibration footage", "reference recording", "setup video", "alignment clip"
for one thing. Strings such as "flexible, powerful, accurate, and user-friendly".

**Repair:** one term per concept, reused. Replace adjective strings with facts or measurements.
Adjectives should distinguish, not decorate.

## 14. False certainty and empty hedging

Symptom: ensures, guarantees, always, never, eliminates, where the condition is not absolute.
Or stacked hedges: "may potentially be likely to". A modal ("can", "may"), an approximation
("about", "roughly", "on the order of") and a range each qualify a claim, so any two on the same
claim are a stack: "can show on the order of a hundred deer a day" ("can" is enough), "about half
a mile to a mile" (the range already says the figure is approximate). Two qualifiers are fine when
they qualify different things, such as how often and how much.

**Repair:** pick the right level and use one expression. *Causes* for supported causation.
*Is associated with* for observed association. *May cause* for a plausible mechanism. *I have
found* for repeated experience. *In this test* for a result of limited scope.

## 15. Developer and review-room language

Symptom: smoke test, sanity check, load-bearing, source of truth, edge case, failure mode,
"grounded in the source material", "the source confirms", "the evidence base", smoking gun —
leaking into reader-facing prose.

**When it is fine:** internal engineering notes, and genuinely technical discussion where
"failure mode" is the accurate term.

**Repair:** name the action. "Open the CSV and verify the expected rows, units, and object names."

## 16. Chatbot framing

Symptom: "Let's take a closer look." · "Here's the thing." · "You might be wondering…" ·
"Imagine trying to…" · "Don't worry." · "You're all set." · "Ready to get started?" ·
reassurance before a hard procedure · praising the reader for an ordinary step · reflexive
"Additionally", "Moreover", "Furthermore".

**When it is fine:** direct second person in a procedure is often correct. It is the reassurance
and the chat mannerisms that do not belong.

**Repair:** use a heading, a direct instruction, or a stated logical connection.

---

## 17. Meta-commentary on structure

Symptom: sentences that describe the shape of the information instead of giving it. "X is its
own case." · "The answer has a name." · "There are two parts to this." · "That leaves one
question." · "This is where it gets interesting."

**When it is fine:** when what follows is convoluted enough that the reader needs the frame to
follow it, such as a four-way branch of conditions. A list sentence that carries content ("Six
kinds of country hold October bucks: ...") is not meta-commentary. Describing one attribute of a
thing never qualifies.

**Repair:** delete the sentence and start with the information it announced.

## 18. Separate naming sentences

Symptom: a sentence spent only on giving something a name. "The common error has a name: the
nursery trap." · "Call it the bump rule." · "The working name for this is..." · names described
as provisional ("working name", "for now").

**When it is fine:** almost never in finished prose. A provisional name is the writer's
bookkeeping.

**Repair:** name the thing inside the sentence that introduces it ("...the cover hunters call
hidey holes"), or at least shorten to "is called X".

## 19. Forking parses

Symptom: read from left to right, a phrase can attach in two ways, and the reader learns which
was meant only later in the sentence. The cases:

- A sentence-initial reduced relative clause that the reader first parses as the main verb. "A
  buck watched for a week in an alpine basin is gone..." · "Data collected under drought show..."
  when the subject is long. Worse in speech, where the reader cannot re-scan.
- A long introductory phrase with no comma before the main clause, so that its last words run
  into the subject. "In the 40 plots where both were recorded they differ in 12."
- A pronoun or quantifier (*both*, *each*, *these*, *the latter*) whose noun is in an earlier
  sentence.

The cases compound. The plots sentence has all of the second and third, and it also drops the
noun after "12" (entry 28).

**When it is fine:** short, unambiguous cases ("Results reported here use...").

**Repair:** stop at each phrase boundary and ask whether there is only one way to go on. Put the
subject and the main verb early, add the comma after the opener, restore the relative pronoun ("a
buck that was watched"), and replace a distant pronoun with its noun. "Both observers recorded 40
of the plots, and their counts differ in 12 of those 40."

## 20. Inanimate agency

Symptom: things without agency deciding, choosing, wanting, telling or knowing. "Temperature
decides the side." · "The model wants more data." · "The map tells you." · "The data know."

**When it is fine:** occasional idiomatic use in informal text. It is the habit that reads as
machine prose.

**Repair:** use a verb that does not imply intent (*determines*, *sets*, *shows*, *requires*), or
name the actual agent.

## 21. Orphaned references across paragraph breaks

Symptom: a paragraph that opens on "This", "That pattern", "The side", "He" or "the [thing]"
whose referent appears only in the previous paragraph. Also "the" used where the referent is not
clear in the current sentence.

**When it is fine:** when the referent is unmistakable and close, such as a single subject that
has run through several paragraphs. In audio the tolerance is lower than on the page.

**Repair:** restate the referent in content words, accepting some repetition ("Temperature
determines which side the buck beds on"). Do not substitute a stock transition.

## 22. Formulaic short topic sentences

Symptom: most paragraphs open on a short declarative or teaser of eight words or fewer, with the
substance deferred to the second sentence. Measurable: first sentences far shorter than the
paragraph's other sentences.

**When it is fine:** a short opener that states the paragraph's whole claim, used some of the time.

**Repair:** vary the opener: the condition first, the mechanism first, the contrasting case first,
or the claim at full length with its qualifier.

## 23. Imprecise diction

Symptom: a word that the context lets the reader take two ways, one of them wrong, or a word chosen
for sound over exact meaning. "Feeding is hardest in the half hour before sunrise" means most
intense, but "hardest" first reads as most difficult.

A second case is the verb that brings a physical image to an abstract relation when a literal
verb is available: "the delay reaches every station" (affects), "the error sits in the second term"
(is in), "the result leans on one site" (depends on), "the estimate lands near 0.4" (is about). The
image misleads most where its physical sense is live in the subject, as *reaches* is in a text
about signals that travel.

**When it is fine:** casual words that are still exact, technical terms in their standard sense,
and settled idioms of the field (a model *fits*, a test *rejects*, evidence *supports*).

**Repair:** use the word that names the measured quantity or quality ("feeding peaks"). Check each
evaluative adjective and adverb for a second reading. For a relation, use the verb that names it:
*affects*, *is in*, *depends on*, *contradicts*, *is about*.

## 24. Empty corroboration

Symptom: a sentence whose only content is that the previous claim is true, known, common or
documented: "A buck that you watched for a week can be gone two days before the opener. In
Colorado's high country that is a known event." "This is well documented." "This happens a lot."

**When it is fine:** the sentence adds a specific source, a count or a condition that changes the
claim.

**Repair:** delete it. If it carries scope or a source, move that into the claim's own sentence:
"In Colorado's high country, a buck that you watched for a week can be gone two days before the
opener."

## 25. New information before old

Symptom: sentences that open on material the reader has not been given, so each lands as a separate
fact instead of a step in a chain. Runs of such sentences read as a list of true statements about a
topic. (Joseph Williams, *Style: Lessons in Clarity and Grace*.)

**When it is fine:** the first sentence of a new section or a deliberate turn to a new question.

**Repair:** open each sentence on something already mentioned or inferable, and end on what is
new, so that one sentence's new end becomes the next one's familiar start.

## 26. Wandering topic strings

Symptom: the grammatical subjects of a paragraph's sentences change nearly every sentence
("Security ... Deer ... The bed ... Real beds ... Several experienced hunters"), so the reader
cannot tell what the paragraph is about.

**When it is fine:** a paragraph whose job is a contrast between two things, which then alternate.

**Repair:** pick the paragraph's topic and keep it as the subject; demote other things to objects
and modifiers. More than three distinct subjects in a paragraph of six or fewer sentences is a flag.

## 27. Unstated logical relations

Symptom: two related claims set side by side, leaving the reader to infer that one causes, limits,
or is an exception to the other.

**When it is fine:** consecutive facts that are simply parts of one description.

**Repair:** name the relation: *because*, *so*, *unless*, *which means*, *but only where*. A stock
transition (*additionally*, *moreover*, *building on that*) asserts a connection without naming it
and is no repair.

## 28. Over-compression

Symptom: a word is left out because the sentence still parses without it, although a first-time
reader needs it to parse the sentence the right way. The writer knows what was meant and does not
see the gap. Common omissions:

- The noun after a numeral or quantifier. "Each station logs two channels, and the archive keeps
  one." One channel, or one station's log?
- The markers of an announced count. "Each sample was checked twice, against the reference and by
  a second analyst." The reader has to match two phrases to "twice" unaided.
- The verb or noun in the second half of a comparison. "The spare reads low, as a damaged sensor
  would."
- *That* after a verb of saying or showing, where the next noun can be taken as the verb's object.
  "The log shows the pump stopped twice."
- The repeated preposition or article in a long parallel series.

The doubt is worse when the verb has a second sense in which it takes no object.

**When it is fine:** the omitted word is in the same clause and has only one candidate.

**Repair:** restore the word. "The archive keeps one channel." "Each sample was checked twice,
first against the reference, and then by a second analyst." One or two short words cost less than
a moment's doubt about how the sentence fits together. Shorten only after the first reading is
secure.

## 29. Compressed statistics

Symptom: a probability, rate, or count is given without the event it measures, the group it was
counted in, or the condition it holds under, so that the reader has to rebuild the claim from the
numbers. "For a faulty seal, about two in a thousand for four of four." Signs: one numeral playing
more than one role in the sentence; "four of four" standing for "all four"; a rate attached to a
noun phrase by a bare "for".

**When it is fine:** a table cell, where the row and column headings supply the event and the
group.

**Repair:** make the event the subject, or the complement of *the chance that*, and say what was
counted, out of what, and under what assumption. "If the faults arise independently, the chance
that all four units have a faulty seal is about two in a thousand." In running prose write "all
four" and "none of the 200", not "four of four" and "0 of 200".

---

## Pre-publication checklist

- Does the opening state the subject or action directly?
- Does each recommendation carry its reason and scope?
- Are measured results, experience, and speculation labeled as what they are?
- Are quantities, units, and conditions preserved?
- Are technical terms used consistently?
- Are all citations and interface claims verified against the source?
- Can any importance announcement, generic transition, or closing summary be deleted?
- Does any sentence explain something the intended reader already knows?
- Does any contrast reject an idea the reader was unlikely to hold?
- Are stock words clustered on the page?
- Can *serves as*, *features*, *offers*, *utilizes*, *leverages* become *is*, *has*, *uses*?
- Can an em dash become ordinary punctuation?
- Does the formatting reflect real information structure, with independent blocks visibly separate?
- Does any sentence describe the structure of what follows instead of saying it?
- Is each new name given inside the sentence that introduces its concept?
- Does any paragraph open on a reference whose antecedent is only in the previous paragraph?
- Could any evaluative word be read the other way?
- Does any claim carry two qualifiers where one would do?
- Does any sentence only confirm that the previous claim is true or common?
- Does each sentence open on something the reader already has, and does each paragraph keep one subject?
- Where consecutive claims are related, is the relation named?
- Read left to right, can any phrase attach in two ways before the sentence settles it?
- Is the noun there after every numeral and quantifier, and is each member of an announced count marked?
- Is each probability or rate a full claim: the chance of what, in what group, under what assumption?
- Does any verb borrow a physical image where a literal verb says the same thing?
- Are the optional commas in: after an introductory clause or phrase, between main clauses, before the last item of a list?
- For this format and audience, should any run of parallel items be a list, or any list be prose?
- Read aloud, does any passage have unnatural symmetry, a dramatic fragment, or a repeated cadence?
- Does it sound like a researcher explaining a method from direct knowledge?

## Research basis

- Juzek & Ward, ACL 2025 — 21 words sharply increased in scientific abstracts and overrepresented
  in ChatGPT output. https://aclanthology.org/2025.coling-main.426/
- Kobak et al., arXiv 2024 — post-ChatGPT style-word shifts across 15M+ biomedical abstracts.
  https://arxiv.org/abs/2406.07016
- Reinhart et al., PNAS 2025 — grammatical and rhetorical differences between human and LLM
  writing. https://doi.org/10.1073/pnas.2422455122
- Wikipedia, "Signs of AI writing" — community catalogue, and a caution against treating isolated
  signs as proof. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Oremus, *The Atlantic*, 2026 — the frequency and visibility of "not X, but Y" constructions in
  current AI prose.
  https://www.theatlantic.com/technology/2026/07/ai-chatbot-writing-tic-negative-parallelism/687892/
- University of Michigan-Dearborn mathematical writing notes — minimizing filler such as "it is
  important to note that". https://www-personal.umd.umich.edu/~brahim/Vitwritingnotes.pdf
