---
name: write-how-to-guides
description: "Use when writing step-by-step instructions a reader will follow in software: how-to pages, tutorials, quick starts, install or setup guides, troubleshooting entries, a README's \"how to run this\" section, and planning their screenshots or video. Covers what each page contains, how steps are built and ordered, and where warnings, expected results and recovery advice go. Use with write-technical-prose for wording. Not for quick answers in chat."
license: CC0-1.0
---

# Writing how-to guides

If `~/.agents/private/overlays/write-how-to-guides.md` exists, read it first; it holds the user's own additions to this skill.

These rules decide what goes into an instruction page and in what order. `write-technical-prose`
decides how each sentence is worded, and its three passes still apply to every page.

Each rule has a number and a strength. `references/evidence.md` gives the review, the studies, and
their limits under the same number. **Strong** means a meta-analysis or several experiments,
**moderate** one or two experiments or evidence from another field, **weak** theory or observation,
and **convention** untested agreement among style guides. Most experiments date from 1984 to 2005,
with novices on office software. The user's preference, or a test on real readers, overrides any rule.

## Before drafting

1. **Write for a reader who arrives in the middle of a task.** Many people open the documentation
   only when they are stuck, and some read it first. Each page states its goal and its starting
   state, and it works without the page before it. *(R1, weak)*
2. **Organize by task and feature.** Keep a feature's steps, its explanation, and its fields on one
   page in a fixed order. Only a tutorial, reference, and background for study get separate
   sections. A procedure gets a task done, and a tutorial teaches a reusable skill: specific steps
   help the first attempt, and explanation and practice help transfer to new tasks.
   `references/page-patterns.md` has the layouts. *(R2, moderate; layout is convention)*
3. **Name tasks in the reader's words and controls in the interface's words.** Title a procedure
   with the reader's task, and use the reader's likely search terms in the title and the opening
   text. Copy each interface label exactly. *(R3, strong on vocabulary, moderate on tasks)*

## Procedures

4. **Open with the frame.** Before step 1, say what the reader will have at the end, when to use the
   procedure, what must already be true, and any irreversible change. *(R4, moderate for order)*
5. **Build each step the same way.** Number the steps. Each step is one action in the imperative, or
   two short actions in the same place with no decision between them. Say where before what ("In the
   **Export** dialog, select **CSV**"). State the action first and its result second. Put a
   condition first only when it decides whether the step applies. Phrase steps positively. Include
   every action from the stated starting state. *(R5, convention, with experiments on three points)*
6. **Group a long procedure under headings that name each part's purpose,** such as "Calibrate the
   cameras". No experiment supports a maximum number of steps. *(R6, moderate)*
7. **Say what the reader should see.** Give the expected result where the response is slow, silent,
   or easy to miss. End with a check that the procedure ran and, where a result can be silently
   wrong, a check that it is valid. Say what each check establishes. *(R7, weak to moderate)*
8. **Put recovery where the error happens.** At each step where a mistake is likely or costly, say
   how to recognize the mistake, what caused it, and how to get back. Quote error messages exactly,
   so that a search finds them. *(R8, moderate; placement is inference)*
9. **Put a warning before the step that it concerns, inside the procedure.** Warn before an action
   that destroys work or can silently invalidate later results, and say how to prevent the loss. A
   precaution that the reader must take is a step and never a note. *(R9, moderate for placement)*
10. **Document one way to do the task.** Give an alternative its own heading. When the path depends
    on several conditions, use a flowchart or a decision tree. *(R10, convention; two experiments)*
    When a page holds two or more alternative procedures, say so before the first of them: name
    each one, say in one line when to use it, and say that a reader needs only one. Otherwise,
    procedures that follow one another on a page read as a sequence. In the sentence that opens each
    alternative's section, repeat when to use it, and say whether it can also repair the result of
    another. *(convention)*

## Explanation

11. **Explain what lets the reader infer, adapt, or diagnose.** An account of how the software works
    belongs when the reader could derive the steps from it. Put a concept that the whole task needs
    before the steps. Put the reason for one action beside it, in a clause ("To lock the scale,
    select **Lock**"). Optional background gets its own page. *(R11, moderate, mixed)*
12. **Cut what does not help the reader decide, act, check, recover, or learn the skill.** Previews,
    summaries, and repetition are the usual candidates. Keep the frame, the expected results, and
    the recovery advice. *(R12, moderate for the approach)*

## Tutorials

13. **Teach with one real task along one tested path.** Supply the sample data, produce a visible
    result early, and leave options out. *(R13, moderate; details are convention)*
14. **Treat every example as something the reader will copy.** Where an example and the text
    disagree, readers follow the example. Use realistic values, run each example, and mark any value
    that fits only the sample data. *(R14, moderate)*
15. **After teaching a skill, set a task that gives the goal and withholds the steps.** Change the
    case so that the reader must choose the procedure, say what the result should be, and give a
    worked answer for after the attempt. *(R15, moderate)*
16. **Write for the novice and let the expert skip.** Help that a novice needs can hinder a reader
    who knows the domain, and missing help costs a novice more than extra help costs an expert. Make
    the extra help easy to pass over. *(R16, strong for learning; no layout tested)*

## Pictures and video

17. **Give each screenshot a job.** Use a screenshot where the reader has to find or recognize
    something on screen. Show enough of the window to locate the target, and the whole window to
    orient a newcomer. Do not add one to every step: the experiments disagree. *(R17, conflicting)*
18. **Mark the target and keep the picture beside its step.** The text alone carries the full
    instruction. *(R18, moderate)*
19. **Draw a diagram for relations that steps convey poorly,** such as geometry. *(R19, moderate)*
20. **Use video for motion that the reader has to learn,** such as a drag. Keep a text version, and
    let the viewer control the pace. *(R20, moderate, from physical tasks)*

## Testing

21. **Have an intended reader follow the page.** In one test, experts predicted under 15% of the
    problems that readers reported. A fresh agent with the software can check that the steps run and
    match the screen, but that does not show that people can use the page. Give the tester the page,
    the materials that it names, and `references/walkthrough-brief.md`. *(R21, moderate)*

## Conventions with no evidence

Style guides disagree on the form of a title ("Export data" or "Exporting data") and on "click" or
"select", and some cap the number of steps. The review found no experiment on any of these. Follow
the project's style guide, or choose once and keep to it. *(R22)*
