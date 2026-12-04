# Page patterns

Each pattern below is a skeleton for one kind of page. The numbers in parentheses are the rules in
`SKILL.md` that the part comes from. The order of the parts follows the rules. The names of the
headings, the lengths, the counts, and any part that cites no rule are conventions, so use the
project's own where it has them.

Choose the pattern by the reader's situation:

| The reader | Pattern |
| --- | --- |
| is working in one part of the software | Feature page |
| wants one task done now, apart from any one feature | Procedure |
| is new and wants to learn the software | Tutorial |
| has just installed the software and wants one result | Quick start |
| has hit a problem | Troubleshooting entry |
| wants to know why or how something works | Explanation |
| wants to look up a fact | Reference |

A concept that the task depends on stays with the task (11).

## Organizing a site

The review found no controlled test of any way to divide a documentation site, so this section is
a convention. It follows from the evidence for organizing by the reader's task (3), from the
observation that readers arrive in the middle of a task (1), and from one observation in which
some readers never opened a separate page of concepts (2).

- **Divide the user guide by feature and task, in the order of the reader's work.** A reader who is
  stuck in one part of the software then finds the steps, the reason, and the field descriptions for
  that part on one page. Do not divide the guide into a section of how-to pages, a section of
  explanations, and a section of reference.
- **Give every page of the user guide the same internal order.** The feature page below sets the
  order. A reader who has used one page then knows where the steps are on the next.
- **Keep two sections apart from the user guide.** A reference section holds what is looked up
  across features, such as keyboard shortcuts, preferences, and commands. A section of background
  holds what is studied away from the task, such as the mathematics of a method. Add a tutorial,
  with sample data, for readers who are new.
- **Mark the kind of content with a heading in the reader's words.** "How a point is computed" tells
  the reader what follows. A badge that says "Explanation" or "Reference" uses the writer's
  vocabulary (3), and the review found no experiment on such labels.
- **Give each procedure and each table of fields a stable anchor.** A help button in the software, a
  search result, or a link from another page can then open at the step or the field instead of the
  top of the page. Keep an anchor when its heading is reworded, because the software may link to it.
- **Split a page when it holds two full procedures.** Each gets its own page and its own frame. A
  long page with one procedure stays whole. A task that spans several features gets a procedure page
  of its own, placed where it falls in the order of the work.

## Feature page

A feature page serves one part of the software, such as one tab or one stage of the work. Most pages
of a user guide are feature pages. The procedure inside it follows the procedure pattern below.

1. **Title.** The task that the feature serves, or the name of the feature as the interface
   shows it (3).
2. **Frame.** What the feature gives the reader and what must already be true (4).
3. **Procedure.** The main task, built as in the procedure pattern below. It comes before any
   description of the window, because the reader who arrives stuck is looking for the step (1).
4. **How it works.** A short account, limited to what lets the reader adapt the steps or diagnose
   a bad result (11). A concept that the whole procedure depends on moves up, before the steps.
   Longer background goes to the background section, with a link.
5. **Fields and options.** A table of the controls, columns, and settings of this feature, with
   the unit and the default of each. A setting that several features share goes in the reference
   section, with a link.
6. **Problems.** Short troubleshooting entries for this feature, each begun with its symptom (8).

## Procedure

A procedure gets one task done for a reader who may have read no other page (1).

1. **Title.** The task in the reader's words, with the terms that the reader would search for (3).
2. **Frame.** Two to four sentences before step 1 that say what the reader will have at the end,
   when to use this procedure, and anything that it changes irreversibly (4).
3. **Before you start.** The last part of the frame: what must already be true, such as the file
   that is open, the mode, and the data that is loaded (4). Link to the procedure that produces each
   condition.
4. **Steps.** Numbered, with one action in each, or two short actions in the same place, and with
   the place stated before the action (5).
   - A procedure of more than about ten steps gets headings that name the purpose of each group (6).
     The figure of ten is a convention.
   - A warning goes immediately before the step that it concerns (9). A precaution that the reader
     must take is a numbered step of its own.
   - An expected result follows a step whose effect is slow, silent, or easy to miss (7).
   - Recovery advice follows a step where a mistake is likely or costly (8).
   - A purpose clause, or one or two sentences of explanation, goes with the step that it explains
     (11).
5. **Check.** How the reader confirms that the procedure ran, and, where a result can be wrong
   without an error, how the reader confirms that the result is valid (7). Say what each check
   establishes and what it leaves open.
6. **Alternative.** A second way to do the task, under its own heading, and only if readers need it
   (10). A path that depends on a chain of conditions goes in a flowchart or a decision tree. When
   the alternatives sit side by side as procedures, put a short "Choose a method" block before the
   first of them that names each one, says when to use it, and says that only one is needed.
7. **Related pages.** Links to the explanation, the reference, and the task that usually comes next.
   A few links are enough.

A step with its optional parts looks like the example below. The interface in it is invented to
show the layout. A published page describes only behavior that the writer has confirmed in the
software, and a recovery only when the writer has confirmed what it restores.

```markdown
3. In the **File** menu, select **Save a Copy**.

> **Warning:** The next step deletes every measurement that depends on the calibration, and you
> cannot undo it.

4. In the **Calibration** panel, select **Clear**.

   The status line changes to "No calibration".

   If **Clear** is greyed out, a measurement is still selected. Press Esc, then try again.
```

## Tutorial

A tutorial teaches a skill that the reader will use again, so it accepts a slower first attempt
in exchange for better performance later (2, 15).

1. **Title and frame.** What the reader will be able to do afterward and what the reader needs (4),
   and how long the tutorial takes. Measure the time on a test reader.
2. **Sample data.** A link to the files, and the state in which the software should start (13).
3. **Guided parts.** Each part is a short procedure that follows the pattern above, along one tested
   path, with no options (13). The first part produces a visible result within a few steps.
   - Include the expected result more often than a procedure would (7).
   - Put the explanation that lets the reader generalize beside the step that it explains (11).
4. **A task without steps after each skill that the reader will reuse.** Change the case so that
   the reader has to choose the procedure. State the goal and the result that the reader should
   get, and withhold the steps (15). Link to a worked answer for the reader to open after the
   attempt. Hints that the reader can open one at a time are a convention.
5. **What to try next.** One or two links.

Every value, file name, and screenshot in a tutorial is an example that the reader will copy, so
run the whole tutorial from a clean start before it is published (14). Mark each value that suits
only the sample data, so that the reader does not carry it into a real project.

## Quick start

A quick start is a short tutorial with one result. Follow the tutorial pattern, keep one guided
part, and leave out the closing task. The review found no experiment on quick starts as a
separate kind of page.

## Troubleshooting entry

A reader with a problem looks for what is on the screen, so the entry begins with the symptom (3,
8).

1. **Title.** The symptom in the reader's words, or the error message quoted exactly.
2. **Symptom.** What the reader sees, in one or two sentences, with the exact message if there is
   one. A wrong result with no message is a symptom too.
3. **Cause.** One or two sentences. If there are several causes, give a check that tells them
   apart. Order them by how often they occur when that has been observed, and otherwise by how
   cheap each check is. If the cause is unknown, say so.
4. **Fix.** Numbered steps, built as in a procedure.
5. **Check.** How the reader confirms that the problem has gone.

Put the same advice, in a shorter form, at the step of the procedure where the problem arises (8).
The troubleshooting entry serves the reader who looks the problem up, and the advice in the
procedure serves the reader who is following the steps.

## Explanation

An explanation page holds the background that is too long to go beside the steps (11). Write it
as ordinary expository prose under `write-technical-prose`. Give it a title that names the
subject, begin with the question that it answers, and link to the procedures that depend on it. A
diagram belongs here when several parts interact (19).

## Reference

A reference page is for looking up a fact. Use the same layout for every entry, so that a reader
who has seen one entry can find the same field in the next. Order the entries as the reader would
look for them: in the order of the interface for menus and panels, and in alphabetical order for
commands and settings. Leave steps out, and link to the procedures. The review found no
experiment on the layout of reference pages for software, so all of this paragraph is convention.

## Additions for scientific software

The review found no experiment on documentation for scientific software, so every item below is a
convention. Each one says where the researcher needs a piece of information in order to act or to
check a result. `write-technical-prose` already governs how units and conditions are worded.

- **A parameter.** Where the reader enters it, say what it measures, its unit or coordinate frame,
  and how the reader obtains the value. In the reference entry, add the accepted range, the
  default, and what changes when the value changes.
- **A long computation.** Say how to tell that the work was accepted, that it is running, and that
  it has finished, and say where the output appears. Say what cancelling or retrying does to
  partial results, if that has been confirmed. Give a duration only together with the workload
  and the hardware on which it was measured.
- **A result that can be wrong without an error.** Say which conditions the result depends on and
  which changes require the step to be repeated. Give the check in physical units. Give a
  tolerance only when the project has established one, and never invent a threshold.
- **A platform difference.** Keep the shared steps together. Name the platform at the first
  control, shortcut, or behavior that differs, and return to the shared steps at the next common
  state.
- **A result that others must reproduce.** Say which inputs, settings, and software version the
  reader needs to keep with an exported result.
