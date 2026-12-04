# Evidence for the how-to rules

Each section below gives the evidence for one rule in `SKILL.md`, under the same number. Read a
section before you depart from its rule, or when a reader asks why a page is built as it is.

## How the review was done

The rules come from a literature review run on 27 November 2026. Eight search agents each covered
one area: minimalist documentation, the comprehension of written procedures, cognitive load and
multimedia learning, screenshots and video, warnings and troubleshooting, practitioner style
guides, how people use documentation, and skill acquisition. Each agent recorded how it had
checked every source. The synthesis was then written from their reports, and every paper cited
here was checked again against the Crossref record for its authors, year, journal, volume, and
pages.

Each entry in the source list at the end carries one of three marks:

- **[F]** the full text was read during the review.
- **[A]** the abstract was read. Most entries have this mark, because most publishers blocked
  access to the full text. A number quoted from such a paper comes from its abstract.
- **[P]** a practitioner page (a style guide or framework) that was fetched and read.

Each rule also carries a grade. **Strong** means a meta-analysis or several experiments.
**Moderate** means one or two experiments, or experiments from a neighboring field. **Weak** means
theory or observation. **Convention** means that style guides agree and the review found no test.
Where a rule goes further than its studies, the section says so.

After the first draft, a second model reviewed the skill and proposed further sources and
corrections. Each proposed source was checked against the paper or its abstract before it was added,
and two proposals whose details could not be confirmed were added only at the level that the
abstract supports.

Sources that could be confirmed only through a search snippet or a secondary description were left
out, and the section "Leads that were not confirmed" lists the more useful of them.

## What kind of evidence this is

Four limits apply to nearly every rule, and the sections below do not repeat them.

- **The readers were novices with office software.** Most experiments used office workers,
  students, or schoolchildren who were learning a word processor, a spreadsheet, or HyperCard. No
  study in the review used researchers who were learning specialized scientific software.
- **The experiments are old and small.** The work on manuals dates mostly from 1984 to 2005, and
  a typical experiment had 20 to 60 participants.
- **A few groups produced most of it.** The studies of minimal manuals, error information, and
  screenshots come largely from IBM's Watson laboratory and from the University of Twente, and
  several were run by the authors of the method under test.
- **Sessions lasted an hour or two.** Few studies tested the readers again later, and those that
  did waited between two and seven days.

The meta-analyses from educational psychology are larger and more recent. They mostly measure how
well students learn from short lessons, and a reader who follows a procedure is doing a different
job. One overview of 29 reviews found that the design of learning material mattered less when
learners set their own pace, as a reader of documentation does, than when the pace was set for
them (Noetel et al. 2021).

---

## R1. The reader arrives in the middle of a task

**Rule.** Write each page so that a reader who is stuck part-way through a task, and who has not
read the page before it, can use it.

**Evidence.** Weak: consistent observation in four studies, with no experiment. The studies disagree
on how many people read before they start.

- In a field study that used diaries and interviews, computer users at work learned by exploring in
  pursuit of a current task. The exploring often needed support from manuals or from other people,
  and exploring that was unrelated to a task was rare (Rieman 1996).
- Of 30 people who used a new domestic appliance, 16 opened the instructions before they started,
  and 27 consulted them at least once during the session. Whether they consulted them depended on
  the task and on how complex it was (Ganier 2009).
- In interviews with 25 computer users, people were as likely to ask a colleague or to experiment as
  to open online help. They reported trouble finding useful search terms, and they were disappointed
  by the level of explanation they found (Novick and Ward 2006).
- A questionnaire given to 69 students and 30 software professionals found that most used
  documentation in at least one situation, and that ease of access determined which source they
  chose (van Loggem 2014). The claim that nobody reads documentation is therefore too strong.
- Carroll and Rosson (1987) explain the pattern by a production bias: people want to get work done,
  so they resist spending time on learning.

**Limits.** These are interviews, diaries, questionnaires, and one observation of an appliance.
The review found no published analytics on how readers enter documentation sites.

## R2. One job for each page

**Rule.** Decide whether a page gets a task done once or teaches a skill, and write it for that
job.

**Evidence.** Moderate for a trade-off that holds under some conditions and not others. The division
into page types is a convention.

- A review of research on procedural instructions concluded that there is "a trade-off between
  usability and learnability. Specific instructions help initial performance, whereas more general
  instructions, requiring problem solving, help learning and transfer" (Eiriksdottir and Catrambone
  2011). It also found that learners usually choose the path of least effort.
- Novices followed specific instructions for a word processor more easily than general ones, and
  they then had great difficulty with new tasks. When the specific instructions were rewritten to
  help readers form a more general procedure, novices could do new tasks without doing worse at
  first (Catrambone 1990).
- Forty-five students learned spreadsheet commands in two ways. For half of the commands they typed
  in a tutorial's solution, and for the other half they solved a problem and then read the
  recommended solution. Training took 331 seconds for each command in the first way and 562 seconds
  in the second. Two days later, they solved 53% of the test problems on commands learned in the
  first way and 71% on commands learned in the second, and correct solutions took 134 seconds
  against 96 seconds (Charney, Reder, and Kusbit 1990).
- In two experiments with a word processor, adding a principle that explained a difficult step to
  general instructions "aided initial performance and later transfer". Adding an example aided
  initial performance and appeared to have no effect on transfer (Catrambone 1995). The trade-off is
  therefore not fixed: explanation can help both.
- The four-way division into tutorials, how-to guides, reference, and explanation is the Diátaxis
  framework (Procida). Its pages argue from analogy and cite no experiment, and the review found no
  controlled test of it. Wayne (2021) argues that it leaves out conceptual overviews and worked
  examples.

**Limits.** In an observation of 11 developers who were using an unfamiliar interface, some never
opened the page of concepts, and the authors recommended placing concepts with the tasks that
need them (Meng, Steinhardt, and Schubert 2019). Rule 11 allows for this.

The layout of a site in `page-patterns.md` (pages by feature and task, one internal order, and
separate sections only for reference and background) is the review's convention. It rests on that
observation, on the evidence for organizing by task (R3), and on R1. No study compared it with a
site divided by kind of content.

## R3. The reader's words for tasks, the interface's words for controls

**Rule.** Title and organize by the reader's task, include the words that a reader would search
for, and copy interface labels exactly.

**Evidence.** Strong that people choose different words. Moderate for organizing by task.

- When people named the same object without prompting, in five domains related to computer
  applications, two people chose the same term with a probability below 0.20. A single name
  chosen by the designer fails 80 to 90 percent of the time in many common situations, and
  accepting many aliases improves success several-fold (Furnas et al. 1987).
- Of 36 people who programmed a digital timer, those whose instructions used the same terms as
  the device spent less time reading, spent less time handling the device, and made fewer errors
  than those whose instructions used different terms (Ganier and Querrec 2012).
- A survey of manuals found that most made help hard to find: they often lacked the keyword that
  a reader with a problem would look for, and they left problem-solving information unmarked or
  misplaced (van der Meij 1996).
- In a test at IBM's Human Factors Laboratory, information organized by the product had a
  failure rate 310% higher than information organized by task, and the task-oriented version
  gave a productivity gain of 41% (Odescalchi 1986). The report gives few details of the test.
- When a manual was revised one feature at a time, learning improved significantly at the stage
  where the manual was made "task-oriented with explicit procedural steps for accomplishing real
  tasks" (Gong and Elkerton 1990).

**Limits.** Placing the search terms in the title, the headings, and the first sentence is the
review's inference, and no study tested it. The vocabulary experiments predate web search. The two
results on organizing by task date from 1986 and 1990.

## R4. The frame before step 1

**Rule.** State the outcome, the occasion, the starting state, and any irreversible effect before
the first step.

**Evidence.** Moderate for placing organizing information first. The four contents of the frame come
from analyses of procedures. - Written directions were read faster when the information that
organizes the steps came before them. Readers did not wait for it when it came late. They guessed
how the steps fitted together, and most of the lost time was spent on the steps themselves (Dixon
1987). - An analysis of procedures, compared in places with a sample of 104 manuals, found four
components: goals, prerequisite states, unwanted states (warnings and problem-solving information),
and actions with their reactions (van der Meij and Gellevij 2004). - Farkas (1999) proposes a
similar structure, and advises that the text before the steps state the goal in the reader's terms,
the prerequisites, and any undesirable consequence, so that the reader can decide whether to go on.

**Limits.** Dixon measured reading time for directions to a fictitious device. The other two
sources are analyses of procedures and not experiments.

## R5. How a step is built

**Rule.** Number the steps, give one action in each, say where before what, state the action
before its result, phrase steps positively, and give every step.

**Evidence.** Mostly convention. Three points have experiments: action before result, positive
phrasing, and giving every step.

- **Numbering, one action, the imperative, and location first** are conventions. The Microsoft
  guide says "Use a separate step for each instruction. It's OK to combine short steps that
  occur in the same place in the UI" and "Make sure that customers know where the action should
  take place before you describe the action." The Google guide says "In general, use one step
  for each action" and "Tell the reader where to complete an action ... before you state the
  action." The Red Hat and GitLab guides agree. The review found no experiment that compared
  numbered steps with a paragraph, or one action in a step with several.
- **Action before result.** Sentences in directions were read faster when the action came before
  the condition that it produces or responds to, as in "Turn the left knob. The alpha meter
  should read 20" (Dixon 1982). Stating an action explicitly helped only readers who were new to
  the domain (Dixon, Faries, and Gabrys 1988).
- **Condition first when it decides whether the step applies** is a convention (Farkas 1999).
  Dixon's conditions were states of a device, so his result does not settle the order of "If you
  use two cameras, ...".
- **Positive phrasing.** Eighty adults read one of two versions of a leaflet on taking a medicine.
  The versions differed only in their negations, and the negations lowered both measured and
  self-rated comprehension (Burgers et al. 2014).
- **Every step given.** The evidence is mixed. A manual that left readers to infer some essential
  information produced better learning than one that stated all of it (Black, Carroll, and
  McGuigan 1986). Against that, explicit steps for real tasks were the change that improved
  another manual (Gong and Elkerton 1990), specific instructions give the better first attempt
  (R2), and across 580 comparisons explicit instruction beat unassisted discovery (d = −0.38 for
  discovery; Alfieri et al. 2011). The rule follows the page's job: a procedure exists for the
  first attempt.

**Limits.** Allowing two short actions in one step only when no decision comes between them is a
convention. The reading-time experiments used small tasks with fictitious devices. The leaflet
experiment is from medicine.

## R6. Purpose headings for long procedures

**Rule.** Break a long procedure into groups of steps, each under a heading that states what the
group achieves.

**Evidence.** Moderate.

- In four experiments, a label for a group of steps in a worked example helped learners form
  subgoals, and learners with subgoals were better at solving new problems that needed changed
  steps. Abstract labels worked better than labels tied to the surface of the example (Catrambone
  1998).
- Novices who were learning to build mobile applications performed better on new tasks when their
  materials labeled the subgoals (Margulieux, Guzdial, and Catrambone 2012).
- People remembered a procedure better when they read three or four steps and then performed them
  than when they read and performed one step at a time. When switching between the instructions and
  the device carried a small cost, people worked in larger chunks and performed better later (Duggan
  and Payne 2001).

**Limits.** The subgoal experiments are in mathematics and programming. Limits on the number of
steps appear in style guides (8 to 10 in the Good Docs Project template, "fit all the steps on
the same screen" in the Microsoft guide) with no experiment behind them.

## R7. What the reader should see

**Rule.** State the expected result where the response is slow, silent, or easy to miss. At the end,
give a check that the procedure ran, and a check that the result is valid where a result can be
wrong without an error.

**Evidence.** Weak to moderate.

- Fifty-nine people aged 60 to 70 followed one of three manuals for a mobile phone. One version
  added verification steps, which let the reader check at the end of a procedure that it had worked.
  The authors report that such steps "can positively affect confidence, motivation, and usability,
  especially when senior users encounter setbacks" (Loorbach, Karreman, and Steehouder 2013).
- Actions and reactions form one of the four components of a procedure (van der Meij and Gellevij
  2004).
- Farkas (1999) advises a statement of feedback only where the response of the system is unusual or
  hard to notice, or where it marks the end of a stage, because a graphical interface usually shows
  its own response.
- The Red Hat guide gives each procedure an optional Verification section.
- Separating a check that the procedure ran from a check that its result is valid is a convention
  that the review adopted for scientific software, where a computation can finish and still give a
  wrong measurement. The review found no experiment on it.

**Limits.** The review found no experiment that tested expected results on their own in
software documentation.

## R8. Recovery where the error happens

**Rule.** At steps where an error is likely or costly, say how to recognize it, what caused it,
and how to recover.

**Evidence.** Moderate for the content of error information, from few laboratories, with one
equivocal result. Its placement is an inference.

- Errors take a large share of a learner's time. In one experiment, learners spent 145 minutes on
  average, almost half of their time, on recovering from errors (Carroll et al. 1987). In another, a
  control group spent almost a quarter of its time recovering from the error states that a training
  interface had blocked (Carroll and Carrithers 1984).
- A manual with ample error information was compared with one that had almost none. Readers of the
  manual with ample error information finished training faster and corrected errors better
  afterward, and the two groups were equally skilled at constructing documents (Lazonder and van der
  Meij 1995).
- An earlier experiment by the same authors, with 42 participants, was equivocal. Error information
  improved the correcting of syntactic errors, and it harmed the detection of semantic errors and
  lengthened the overall time taken to correct (Lazonder and van der Meij 1994).
- A conference meta-analysis put the effect of supporting error recognition and recovery at d = 0.59
  (95% confidence interval 0.22 to 0.96), from three studies with 118 participants in total (Ginns,
  Hollender, and Reimann 2006).
- Quoting an error message exactly follows from R3. The review found no test of it.

**Limits.** In the original minimal-manual experiments, most measures of error recovery favored the
minimal manual without reaching significance. No experiment varied where the error information was
placed while holding its content fixed. Limiting the advice to steps where an error is likely or
costly is the review's reading of the equivocal result and of R12.

## R9. Warnings before the step

**Rule.** Place a warning before the step that it concerns and inside the procedure, state the loss
and how to prevent it, and warn about actions that destroy work or that can invalidate later results
without any sign.

**Evidence.** Moderate for placement, from physical hazards. Limiting the number of warnings is a
convention.

- In two laboratory experiments, a warning placed before a set of instructions was more likely to be
  obeyed than one placed after them (Wogalter et al. 1987).
- Sixty people used a consumer product whose warning was in one of four positions. Between 0% and
  93% of them noticed the warning, depending on its position, and between 0% and 53% complied.
  Warnings that briefly interrupted the task worked better than warnings that did not (Frantz and
  Rhoades 1993).
- A meta-analysis of 30 studies found that compliance was higher when a warning was integrated into
  the task and placed close to the person at risk, and that the effect of warnings on behavior is
  small in absolute terms (Hancock et al. 2020).
- People rated a warning as most effective when it had a signal word, the hazard, the consequence,
  and an instruction (Wogalter et al. 1987).
- On rationing, the Google guide says "Don't use too many notices", "avoid grouping two or more
  notices together", and "Don't use notes to provide information that's necessary for the reader to
  succeed." These are conventions. Which actions deserve a warning is the review's judgment: those
  that destroy work, and those that can invalidate later results without any sign. The second kind
  matters in scientific software, where a mistake that can be undone may still spoil the
  measurements made before it is noticed.

**Limits.** The experiments concern gloves, masks, and consumer products. The review found no
experiment on warnings about data loss in software documentation, and none on whether readers
skip boxed notes.

## R10. One path, and a diagram or table for real branching

**Rule.** Document one way to do the task, and move heavy branching into a flowchart or a decision
tree.

**Evidence.** Two experiments on formats, both with hardware. One path is a convention.

- Two flowchart formats were both better than standard paragraphs for the accuracy and the speed of
  comprehension, and the result held in a later field trial (Kammann 1975).
- Instructions for choosing one of eight buttons on a control panel were given as a flowchart, a
  logical tree, a yes/no tree, a decision table, or a list. "The decision table resulted in more
  errors", and the decision table and the list both took longer than the three diagrams, which did
  not differ from one another (Boekelder and Steehouder 1998). For a chain of decisions, this favors
  a diagram over a table or a list.
- Farkas (1999) observes that a procedure with many conditional steps turns the reader's task from
  following steps into problem solving.
- The Google and GitLab guides tell writers to document one primary method.

**Limits.** Kammann tested flowcharts in printed instructions for a telephone system, and Boekelder
and Steehouder tested one control-panel task. No study in the review tested these formats in
software documentation, and a diagram costs more to maintain and to make accessible than a list.

## R11. Explanation that supports inference

**Rule.** Explain how something works when the explanation lets the reader derive, adapt, or repair
the steps. Keep it short, put the reason for one action beside that action, and put a concept that
the whole task depends on before the steps.

**Evidence.** Moderate. The results are mixed. Most of the results agree that explanation helps when
it bears directly on the steps.

- People who learned a model of a device before its procedures learned the procedures faster,
  retained them better, and simplified inefficient ones more often. The useful content was the
  specific arrangement of components and controls. Motivation, descriptions of components, and
  general principles did not help, and the authors conclude that a model helps when "it supports
  direct and simple inference of the exact steps" (Kieras and Bovair 1984).
- Adding information about how a system works raised cognitive load during reading and lowered the
  reader's confidence, and its only benefit was faster performance on tasks that were completed
  correctly (Karreman and Steehouder 2004).
- A review concluded that information on how a device works improves understanding and performance
  in the long term "only if it is closely related to the procedure", and that information which
  states the purpose of steps is supported by the research (Steehouder, Karreman, and Ummelen 2000).
- Adult novices learned graphics software with help that either listed steps or explained what each
  function does. When the tasks changed so that the learned sequence no longer worked, those with
  the explanations coped better (Dutke and Reimer 2000; two experiments, with 60 and 20
  participants).
- In a study of learning a computer skill from a text, elaborations of syntax helped novices and
  experienced users, and elaborations of concepts gave no reliable improvement (Reder, Charney, and
  Morgan 1986).

- Four groups of 24 learned to find faults in an electrical circuit. Studying the principles before
  training "benefited test task performance when the procedural instructions were detailed but not
  when they were general" (Eiriksdottir and Catrambone 2015). The result supports a short account of
  principles ahead of detailed steps. The experiment did not vary where on a page the account was
  placed.

**Limits.** A later review calls the evidence on explanatory
information "not conclusive" (Karreman, Ummelen, and Steehouder 2005). Moving longer background to
its own page is a convention of Diátaxis, and the observation under R2 that some readers never open
such a page counts against relying on it.

## R12. Cutting by kind of content

**Rule.** Remove content that does not help the reader decide, act, check, recover, or learn the
skill, and keep what does.

**Evidence.** Moderate for the whole approach. No single cut has been tested alone.

- The Minimal Manual had 45 pages, less than a quarter of the length of the commercial manual that
  it replaced. Its authors removed previews, reviews, repetition, the introduction, and the
  troubleshooting appendix, and they added error recovery and open-ended exercises. In one
  experiment with 19 office workers, its readers needed 40% less time to learn. In a second, with 32
  participants, its readers completed 58% more subtasks (Carroll et al. 1987).
- The result was replicated with 64 Dutch students: readers of the minimal manual "learned faster
  and better" (Lazonder and van der Meij 1993).
- A conference meta-analysis of 13 effects gave an overall d of 1.12 in favor of minimalist material
  (95% confidence interval 0.83 to 1.41; Ginns, Hollender, and Reimann 2006). The 13 effects compare
  minimalist designs with system-centered ones, and their outcome measures are mixed. The same paper
  pooled three studies, with 120 participants in total, on removing extraneous text, and found d =
  0.89 (95% confidence interval 0.36 to 1.42).
- Carroll and van der Meij (1996) list the reading of minimalism as brevity among ten
  misconceptions, and Williams and Farkas (1992) say that practitioners often misread it that way.
  The four principles of minimalism are an action-oriented approach, tasks anchored in the reader's
  domain, support for recognizing and recovering from errors, and support for reading to do, to
  study, and to locate (van der Meij and Carroll 1998).
- Interesting material that is irrelevant to the goal lowers retention and transfer in lessons (Rey
  2012, a meta-analysis of 39 effects).

**Limits.** Each minimal manual differed from its comparison in many ways at once. Williams and
Farkas (1992) argue that guided exploration, the part of minimalism that asks readers to work
steps out, is the questionable part for anything complex. R5 follows them.

## R13. One real task along one tested path

**Rule.** Build a tutorial around a task that the reader recognizes, with supplied data and an
early result.

**Evidence.** Moderate, as part of the tested minimal manuals. The details are conventions.

- Real tasks and an immediate start belong to the first two minimalist principles (R12), and they
  were part of every manual tested under R12.
- Learners who set their own goals by exploring did no better at a later test than those who
  followed tutorials, and both did worse than those who solved set problems. The authors conclude
  that learners with little knowledge of a domain have difficulty setting useful goals (Charney,
  Reder, and Kusbit 1990). The rule infers from this that a tutorial should supply the task.
- The Diátaxis pages on tutorials advise visible results early and often, a single path with no
  options, and testing until the tutorial works for every reader.

**Limits.** The review found no experiment on sample data, or on realistic examples against toy
ones, in software tutorials.

## R14. Examples are copied

**Rule.** Make every example correct, realistic, and consistent with the text around it.

**Evidence.** Moderate.

- In six experiments, people were given instructions that described one procedure and an example
  that showed another. Most followed the example and disregarded the instructions. Stressing the
  importance of the instructions weakened the effect and did not remove it (LeFevre and Dixon
  1986).
- Among 11 developers observed with an unfamiliar interface, examples that could not be copied
  and run were a reported barrier (Meng, Steinhardt, and Schubert 2019).

**Limits.** LeFevre and Dixon used a reasoning task and not software. Realistic values are a
convention (see the limits of R13).

## R15. A closing task without steps

**Rule.** After the guided part of a tutorial, set a task that states the goal and the expected
result and leaves the steps to the reader.

**Evidence.** Moderate.

- Solving a problem and then reading its solution led to longer training, and to faster and more
  successful performance two days later, than typing in a tutorial's solution (see R2 for the
  figures). A separate group of 20 who explored freely solved 54% of the test problems, no more than
  the tutorial condition (Charney, Reder, and Kusbit 1990). The learners saw a worked solution after
  each attempt, so the result supports a task followed by an answer and not a task alone.
- Across two experiments on worked examples, removing the worked steps one at a time, together with
  prompts to name the principle behind each step, "produced medium to large effects on near and far
  transfer without requiring additional time on task" (Atkinson, Renkl, and Merrill 2003). The
  review read only the abstract, which does not give the samples or the subject taught.
- Among 51 experienced computer users, exercises produced better times and fewer errors than guided
  exploration, and adding exploration to the exercises added nothing (Wiedenbeck, Zila, and
  McConnell 1995).
- People who watched animated demonstrations were faster and more accurate during training than
  people who read text. Seven days later, the readers of text were faster and equally accurate. The
  authors attribute the poor retention to mimicry (Palmiter and Elkerton 1993).
- Performance during instruction is an unreliable index of learning, and some manipulations affect
  the two in opposite directions (Soderstrom and Bjork 2015).

**Limits.** The meta-analysis of error management training, a method that withholds guidance and
encourages errors, found d = 0.44 across 24 studies, and its authors note that direct instruction
may serve as well when the goal is one known procedure (Keith and Frese 2008). The closing task
therefore belongs in tutorials and not in procedures. How often to set one is a convention.

## R16. Novices and experts

**Rule.** Supply the help that a novice needs, and arrange it so that an experienced reader can
pass over it.

**Evidence.** Strong for the effect on learning. No study tested a layout that serves both, and the
meta-analysis does not measure how long readers take.

- A meta-analysis of 60 experimental studies with 5,924 participants found that learners with little
  prior knowledge learn better from instruction that gives more assistance (d = 0.505), and that
  learners with much prior knowledge learn better from instruction that gives less (d = −0.428).
  The effect is not symmetrical: "providing novices with assistance has a stronger effect than
  withholding assistance from experts" (Tetzlaff et al. 2025).
- Explicit statements of action helped only readers who were new to a domain (Dixon, Faries, and
  Gabrys 1988).

**Limits.** The meta-analysis covers instruction in general and not documentation.

## R17. Screenshots with a job

**Rule.** Use a screenshot to help the reader find or recognize something, show the whole window
when the purpose is orientation, and do not add one to every step.

**Evidence.** Moderate, and the experiments conflict.

- College students who used a manual with screens transferred files significantly more slowly, and
  found the manual less helpful, than students whose manual described the buttons and icons or used
  text alone (Nowaczyk and James 1993).
- Three manuals with identical text were compared: one with no pictures, one with captures of part
  of the screen, and one with captures of the full screen. As a job aid, the three did not differ.
  For learning, the manual with no pictures and the full-screen manual were both better than the
  partial-screen manual. The authors write that the study "does not yield convincing evidence to
  support the presence of screen captures in manuals" (Gellevij et al. 1999).
- Forty-two people learned Excel from a text manual, a manual with full-screen captures, or a manual
  that mixed partial and full captures. The groups did not differ in learning or in training time,
  and readers of the two manuals with captures switched attention more often (Gellevij and van der
  Meij 2002).
- Forty-four students learned a complex application from a manual with or without pictures. The
  manual with pictures gave a stronger mental model of the program and faster location of the
  elements of its windows (Gellevij et al. 2002).
- Among three designs of an introduction to Windows 95, tested on 48 novices, the best needed 25%
  less training time and gave 60% better retention. It used full-screen images set beside the
  instructions in two columns (van der Meij 2000).
- People located information in appliance instructions fastest when text and picture appeared
  together (Ganier 2009).

**Limits.** The interfaces are from the 1990s. The finding that full-screen captures beat
partial ones conflicts with the advice of the Google and GitHub guides to crop tightly, and the
study of Windows 95 varied the kind of image and the layout together. The style guides give
maintenance, accessibility, and translation as reasons to use few screenshots, and the review
found no measurement of those costs.

## R18. Marked targets, pictures beside steps, complete text

**Rule.** Mark what the picture is there to show, keep the picture beside the step that it
illustrates, and make the text complete without it.

**Evidence.** Moderate. The meta-analyses come from lessons and not from procedures.

- A meta-analysis of 103 studies found that signaling (cues that direct attention to the relevant
  part) improved retention (g = 0.53) and transfer (g = 0.33) (Schneider et al. 2018). A second
  meta-analysis, of 29 studies, found d = 0.38 for signaling (Alpizar, Adesope, and Wong 2020).
- Across 58 comparisons with 2,426 participants, learners did better when related words and pictures
  were placed together than when they were apart (g = 0.63; Schroeder and Cenkci 2018).
- With a CAD/CAM package, placement mattered only for material whose elements had to be held in mind
  together. For such material, a manual that integrated its information was far better than formats
  that needed continual switching to the computer. For material whose elements could be learned one
  at a time, format made no difference (Chandler and Sweller 1996).
- That the text must be complete without the picture is a convention of the Google and GitHub
  guides, and an accessibility requirement.

**Limits.** In a first-aid task, text and pictures worked as well apart as together (Michas and
Berry 2000). A systematic review of 41 comparisons found that measures of cognitive load do not
support the usual explanation of the placement effect (Schroeder and Cenkci 2020), so the rule
is better stated as a rule of layout than as a claim about load.

## R19. Diagrams for interacting parts

**Rule.** Use a diagram where several things have to be understood together and a list of steps
conveys their relations poorly.

**Evidence.** Moderate, from one laboratory and from outside software.

- In five experiments on electrical and geometric tasks, how well instructions were understood
  depended on how much their elements interacted. A diagram helped where it gave a schema that
  held the interacting elements together (Marcus, Cooper, and Sweller 1996).

**Limits.** The tasks were electrical and geometric. The review found no test of diagrams in
software documentation.

## R20. Video for motion, text always

**Rule.** Use video or animation where the motion is what the reader has to learn, keep a text
version, and give the viewer control.

**Evidence.** Moderate.

- A meta-analysis of 26 studies found an overall advantage of animation over static pictures of d =
  0.37, and of d = 1.06 where the knowledge to be acquired was procedural-motor (Höffler and Leutner
  2007). A later meta-analysis of 61 studies found a smaller overall advantage, g = 0.23 (Berney and
  Bétrancourt 2016).
- Animated demonstrations of HyperCard gave faster training and worse performance a week later than
  text (Palmiter and Elkerton 1993; see R15).
- Forty-two undergraduates in software engineering learned a tool from a video, from a text of equal
  content, or from both. The text group finished the tutorial faster, the video group applied the
  content faster, and final performance was about the same. Participants who had both preferred
  video for learning new content and text for looking up what they had missed (Käfer, Kulesz, and
  Wagner 2017).
- In a tutorial on Excel, pauses that were inserted into a video did not improve transfer or lower
  cognitive load, and learners managed with the pause and rewind controls (Garrett 2020).
- A systematic review of 113 papers on instructional video found support for coherence, segmenting,
  and learner control, and none for the redundancy and modality principles (Fyfield, Henderson, and
  Phillips 2022).
- In a study of 111 pupils in the fifth and sixth grades who learned formatting in Word, two
  tutorials gave better post-test results than a paper tutorial: a video tutorial, and a video
  preview followed by a paper procedure. A paper preview followed by a video procedure did not (van
  der Meij and van der Meij 2014). The comparison did not isolate mouse movements. The review read a
  summary of the abstract.
- Eleven guidelines for videos that teach software are given by van der Meij and Hopfner (2022).

**Limits.** The large effect for procedural-motor knowledge comes from physical tasks. The review
found no test of it for actions with a mouse and keyboard. Keeping a text version of every video is
a convention that rests on accessibility and on the preference reported by Käfer and colleagues.

## R21. Testing on a reader

**Rule.** Test a page by having an intended reader who has not seen it follow it with the software.
An agent's run checks that the steps execute, and it is reported separately.

**Evidence.** Moderate.

- Technical writers and subject experts were asked to predict the problems that readers had reported
  in a government brochure about alcohol. "On average, they predicted less than 15% of the reader
  problems", and the experts agreed little with one another (Lentz and de Jong 1997).
- The Minimal Manual was developed by repeated testing with learners (Carroll et al. 1987).
- A first attempt that goes smoothly does not show that a tutorial taught anything (Soderstrom and
  Bjork 2015; see R15).

- In a study of more than 600 software tutorials with nearly 15,000 blocks of code, a naive
  automated strategy could execute only 26% of the blocks (Mirhosseini and Parnin 2020). Automated
  execution therefore finds many failures. It measures whether instructions run, and not whether a
  reader understands them or recognizes a bad result.

**Limits.** The comparison of experts with readers used one brochure and no software. The review
found no comparison of an agent's walkthrough with the problems that human readers have, so the
agent's run stands in for nothing but execution.

## R22. Conventions with no evidence

The Red Hat guides disagree with each other on the form of a title: the modular documentation
guide asks for a gerund, and the supplementary style guide asks for an imperative. GitLab asks
for an active verb and a noun, and Diátaxis for "How to ...". The Google guide allows "click",
and the Microsoft guide avoids it. Limits on the number of steps are covered under R6. The
review found no experiment on any of these questions.

---

## Findings that did not become rules

- **Documentation for scientific software.** The review found no experiment. The additions in
  `page-patterns.md` are conventions that draw on guidance for researchers: record the name and
  version of each program and "the exact parameters and inputs that were used" (Sandve et al. 2013),
  and "document the rationale for selecting any default parameter" (Karimzadeh and Hoffman 2018). In
  an experiment on interfaces, people preferred to have a progress indicator during a wait (Myers
  1985), which concerns the software and not the wording of a page.
- **Motivational text.** Reassurance and personal stories are already excluded by
  `write-technical-prose`. The one experiment that the review found supports verification steps (R7)
  at least as much as it supports stories (Loorbach, Karreman, and Steehouder 2013).
- **Information Mapping.** Two experiments, with 65 and 76 participants, found "hardly any
  statistically significant effects" of this structured-writing method on performance (Jansen 2002).
- **Error management training.** The method works as a design for training (Keith and Frese 2008),
  and it is not a format for a page. R8 and R15 take from it only what a page can carry.
- **Lists of frequently asked questions, collapsible sections, and tabs for each operating system.**
  The review found practitioner opinion on each and no experiment.

## Leads that were not confirmed

These sources were seen only in snippets or secondary descriptions, and each would be worth
reading before the rule it bears on is revised.

- Wright and Reid (1973), *Journal of Applied Psychology* 57(2), on alternatives to prose for
  complex contingencies (R10).
- van der Meij and van der Meij (2013), the eight guidelines for instructional video that the
  2022 paper updates (R20).
- van der Meij and Flacke (2020), a review of documentation that includes errors (R8).
- Virtaluoto, Suojanen, and Isohella (2021), a revision of the minimalist heuristics as a review
  checklist (R12).
- The standards IEC/IEEE 82079-1:2019 and ISO/IEC/IEEE 26514, and ANSI Z535.6 on safety messages
  in manuals (R9), none of which was read.
- The full text of the experiments by Dixon, by Lazonder and van der Meij, and by Gellevij and
  colleagues, for their sample sizes and effect sizes.

---

## Sources

Alfieri, L., Brooks, P. J., Aldrich, N. J., and Tenenbaum, H. R. (2011). Does discovery-based
instruction enhance learning? *Journal of Educational Psychology* 103(1), 1–18.
https://doi.org/10.1037/a0021017 [A]

Alpizar, D., Adesope, O. O., and Wong, R. M. (2020). A meta-analysis of signaling principle in
multimedia learning environments. *Educational Technology Research and Development* 68(5),
2095–2119. https://doi.org/10.1007/s11423-020-09748-7 [A]

Atkinson, R. K., Renkl, A., and Merrill, M. M. (2003). Transitioning from studying examples to
solving problems: effects of self-explanation prompts and fading worked-out steps. *Journal of
Educational Psychology* 95(4), 774–783. https://doi.org/10.1037/0022-0663.95.4.774 [A]

Berney, S., and Bétrancourt, M. (2016). Does animation enhance learning? A meta-analysis.
*Computers & Education* 101, 150–167. https://doi.org/10.1016/j.compedu.2016.06.005 [A]

Black, J. B., Carroll, J. M., and McGuigan, S. M. (1986). What kind of minimal instruction manual
is the most effective. *ACM SIGCHI Bulletin* 18(4), 159–162.
https://doi.org/10.1145/1165387.275623 [A]

Boekelder, A., and Steehouder, M. (1998). Selecting and switching: some advantages of diagrams
over tables and lists for presenting instructions. *IEEE Transactions on Professional
Communication* 41(4), 229–241. https://doi.org/10.1109/47.735365 [A]

Burgers, C., Beukeboom, C. J., Sparks, L., and Diepeveen, V. (2014). How (not) to inform patients
about drug use: use and effects of negations in Dutch patient information leaflets.
*Pharmacoepidemiology and Drug Safety* 24(2), 137–143. https://doi.org/10.1002/pds.3679 [A]

Carroll, J. M., and Carrithers, C. (1984). Training wheels in a user interface. *Communications
of the ACM* 27(8), 800–806. https://doi.org/10.1145/358198.358218 [A]

Carroll, J. M., and Rosson, M. B. (1987). Paradox of the active user. In J. M. Carroll (Ed.),
*Interfacing Thought: Cognitive Aspects of Human-Computer Interaction*. MIT Press. [A]

Carroll, J. M., and van der Meij, H. (1996). Ten misconceptions about minimalism. *IEEE
Transactions on Professional Communication* 39(2), 72–86. https://doi.org/10.1109/47.503271 [A]

Carroll, J. M., Smith-Kerker, P. L., Ford, J. R., and Mazur-Rimetz, S. A. (1987). The Minimal
Manual. *Human-Computer Interaction* 3(2), 123–153.
https://doi.org/10.1207/s15327051hci0302_2 [F]

Catrambone, R. (1990). Specific versus general procedures in instructions. *Human-Computer
Interaction* 5(1), 49–93. https://doi.org/10.1207/s15327051hci0501_2 [A]

Catrambone, R. (1995). Following instructions: effects of principles and examples. *Journal of
Experimental Psychology: Applied* 1(3), 227–244. https://doi.org/10.1037/1076-898x.1.3.227 [A]

Catrambone, R. (1998). The subgoal learning model: creating better examples so that students can
solve novel problems. *Journal of Experimental Psychology: General* 127(4), 355–376.
https://doi.org/10.1037/0096-3445.127.4.355 [A]

Chandler, P., and Sweller, J. (1996). Cognitive load while learning to use a computer program.
*Applied Cognitive Psychology* 10(2), 151–170.
https://doi.org/10.1002/(SICI)1099-0720(199604)10:2<151::AID-ACP380>3.0.CO;2-U [A]

Charney, D., Reder, L., and Kusbit, G. W. (1990). Goal setting and procedure selection in
acquiring computer skills: a comparison of tutorials, problem solving, and learner exploration.
*Cognition and Instruction* 7(4), 323–342. https://doi.org/10.1207/s1532690xci0704_3 [F]

Dixon, P. (1982). Plans and written directions for complex tasks. *Journal of Verbal Learning
and Verbal Behavior* 21(1), 70–84. https://doi.org/10.1016/S0022-5371(82)90456-X [A]

Dixon, P. (1987). The processing of organizational and component step information in written
directions. *Journal of Memory and Language* 26(1), 24–35.
https://doi.org/10.1016/0749-596X(87)90060-X [A]

Dixon, P., Faries, J., and Gabrys, G. (1988). The role of explicit action statements in
understanding and using written directions. *Journal of Memory and Language* 27(6), 649–667.
https://doi.org/10.1016/0749-596X(88)90013-7 [A]

Duggan, G. B., and Payne, S. J. (2001). Interleaving reading and acting while following
procedural instructions. *Journal of Experimental Psychology: Applied* 7(4), 297–307.
https://doi.org/10.1037/1076-898X.7.4.297 [A]

Dutke, S., and Reimer, T. (2000). Evaluation of two types of online help for application
software. *Journal of Computer Assisted Learning* 16(4), 307–315.
https://doi.org/10.1046/j.1365-2729.2000.00143.x [A]

Eiriksdottir, E., and Catrambone, R. (2011). Procedural instructions, principles, and examples:
how to structure instructions for procedural tasks to enhance performance, learning, and
transfer. *Human Factors* 53(6), 749–770. https://doi.org/10.1177/0018720811419154 [A]

Eiriksdottir, E., and Catrambone, R. (2015). The effects of timing of exposure to principles and
procedural instruction specificity on learning an electrical troubleshooting skill. *Journal of
Experimental Psychology: Applied* 21(4), 383–394. https://doi.org/10.1037/xap0000065 [A]

Farkas, D. K. (1999). The logical and rhetorical construction of procedural discourse.
*Technical Communication* 46(1), 42–54.
https://faculty.washington.edu/farkas/dfpubs/Farkas-ConstructionOfProceduralDiscourse.pdf [F]

Frantz, J. P., and Rhoades, T. P. (1993). A task-analytic approach to the temporal and spatial
placement of product warnings. *Human Factors* 35(4), 719–730.
https://doi.org/10.1177/001872089303500410 [A]

Furnas, G. W., Landauer, T. K., Gomez, L. M., and Dumais, S. T. (1987). The vocabulary problem in
human-system communication. *Communications of the ACM* 30(11), 964–971.
https://doi.org/10.1145/32206.32212 [A]

Fyfield, M., Henderson, M., and Phillips, M. (2022). Improving instructional video design: a
systematic review. *Australasian Journal of Educational Technology*, 150–178.
https://doi.org/10.14742/ajet.7296 [A]

Ganier, F. (2009). Observational data on practical experience and conditions of use of written
instructions. *Journal of Technical Writing and Communication* 39(4), 401–415.
https://doi.org/10.2190/TW.39.4.d [A]

Ganier, F., and Querrec, R. (2012). TIP-EXE: a software tool for studying the use and
understanding of procedural documents. *IEEE Transactions on Professional Communication* 55(2),
106–121. https://doi.org/10.1109/TPC.2012.2194600 [A]

Garrett, N. (2020). Segmentation's failure to improve software video tutorials. *British Journal
of Educational Technology* 52(1), 318–336. https://doi.org/10.1111/bjet.13000 [A]

Gellevij, M., and van der Meij, H. (2002). Screen captures to support switching attention. *IEEE
Transactions on Professional Communication* 45(2), 115–122.
https://doi.org/10.1109/TPC.2002.1003694 [A]

Gellevij, M., van der Meij, H., de Jong, T., and Pieters, J. (1999). The effects of screen
captures in manuals: a textual and two visual manuals compared. *IEEE Transactions on
Professional Communication* 42(2), 77–91. https://doi.org/10.1109/47.768161 [A]

Gellevij, M., van der Meij, H., de Jong, T., and Pieters, J. (2002). Multimodal versus unimodal
instruction in a complex learning context. *The Journal of Experimental Education* 70(3),
215–239. https://doi.org/10.1080/00220970209599507 [A]

Ginns, P., Hollender, N., and Reimann, P. (2006). Meta-analysis of the minimalist training model.
Paper presented at the annual meeting of the American Educational Research Association, San
Francisco. ERIC ED491708. [F]

Gong, R., and Elkerton, J. (1990). Designing minimal documentation using a GOMS model: a
usability evaluation of an engineering approach. *Proceedings of CHI '90*, 99–107.
https://doi.org/10.1145/97243.97261 [A]

Hancock, P. A., Kaplan, A. D., MacArthur, K. R., and Szalma, J. L. (2020). How effective are
warnings? A meta-analysis. *Safety Science* 130, 104876.
https://doi.org/10.1016/j.ssci.2020.104876 [A]

Höffler, T. N., and Leutner, D. (2007). Instructional animation versus static pictures: a
meta-analysis. *Learning and Instruction* 17(6), 722–738.
https://doi.org/10.1016/j.learninstruc.2007.09.013 [A]

Jansen, C. (2002). Reflecting on Information Mapping: does the method live up to the
expectations? *Proceedings of the IEEE International Professional Communication Conference*,
307–318. https://doi.org/10.1109/IPCC.2002.1049113 [A]

Käfer, V., Kulesz, D., and Wagner, S. (2017). What is the best way for developers to learn new
software tools? An empirical comparison between a text and a video tutorial. *The Art, Science,
and Engineering of Programming* 1(2). https://doi.org/10.22152/programming-journal.org/2017/1/17
[A]

Kammann, R. (1975). The comprehensibility of printed instructions and the flowchart alternative.
*Human Factors* 17(2), 183–191. https://doi.org/10.1177/001872087501700209 [A]

Karimzadeh, M., and Hoffman, M. M. (2018). Top considerations for creating bioinformatics
software documentation. *Briefings in Bioinformatics* 19(4), 693–699.
https://doi.org/10.1093/bib/bbw134 [F]

Karreman, J., and Steehouder, M. (2004). Some effects of system information in instructions for
use. *IEEE Transactions on Professional Communication* 47(1), 34–43.
https://doi.org/10.1109/TPC.2004.824286 [A]

Karreman, J., Ummelen, N., and Steehouder, M. (2005). Procedural and declarative information in
user instructions: what we do and don't know about these information types. *Proceedings of the
International Professional Communication Conference*, 328–333.
https://doi.org/10.1109/IPCC.2005.1494193 [A]

Keith, N., and Frese, M. (2008). Effectiveness of error management training: a meta-analysis.
*Journal of Applied Psychology* 93(1), 59–69. https://doi.org/10.1037/0021-9010.93.1.59 [F]

Kieras, D. E., and Bovair, S. (1984). The role of a mental model in learning to operate a device.
*Cognitive Science* 8(3), 255–273. https://doi.org/10.1207/s15516709cog0803_3 [A]

Lazonder, A. W., and van der Meij, H. (1993). The minimal manual: is less really more?
*International Journal of Man-Machine Studies* 39(5), 729–752.
https://doi.org/10.1006/imms.1993.1081 [A]

Lazonder, A. W., and van der Meij, H. (1994). Effect of error information in tutorial
documentation. *Interacting with Computers* 6(1), 23–40.
https://doi.org/10.1016/0953-5438(94)90003-5 [A]

Lazonder, A. W., and van der Meij, H. (1995). Error-information in tutorial documentation:
supporting users' errors to facilitate initial skill learning. *International Journal of
Human-Computer Studies* 42(2), 185–206. https://doi.org/10.1006/ijhc.1995.1009 [A]

LeFevre, J.-A., and Dixon, P. (1986). Do written instructions need examples? *Cognition and
Instruction* 3(1), 1–30. https://doi.org/10.1207/s1532690xci0301_1 [A]

Lentz, L., and de Jong, M. (1997). The evaluation of text quality: expert-focused and
reader-focused methods compared. *IEEE Transactions on Professional Communication* 40(3),
224–234. https://doi.org/10.1109/47.649557 [A]

Loorbach, N., Karreman, J., and Steehouder, M. (2013). Verification steps and personal stories in
an instruction manual for seniors: effects on confidence, motivation, and usability. *IEEE
Transactions on Professional Communication* 56(4), 294–312.
https://doi.org/10.1109/TPC.2013.2286221 [A]

Marcus, N., Cooper, M., and Sweller, J. (1996). Understanding instructions. *Journal of
Educational Psychology* 88(1), 49–63. https://doi.org/10.1037/0022-0663.88.1.49 [A]

Margulieux, L. E., Guzdial, M., and Catrambone, R. (2012). Subgoal-labeled instructional material
improves performance and transfer in learning to develop mobile applications. *Proceedings of
the Ninth Annual International Conference on International Computing Education Research*, 71–78.
https://doi.org/10.1145/2361276.2361291 [A]

Meng, M., Steinhardt, S., and Schubert, A. (2019). How developers use API documentation: an
observation study. *Communication Design Quarterly* 7(2), 40–49.
https://doi.org/10.1145/3358931.3358937 [F]

Michas, I. C., and Berry, D. C. (2000). Learning a procedural task: effectiveness of multimedia
presentations. *Applied Cognitive Psychology* 14(6), 555–575.
https://doi.org/10.1002/1099-0720(200011/12)14:6<555::AID-ACP677>3.0.CO;2-4 [A]

Mirhosseini, S., and Parnin, C. (2020). Docable: evaluating the executability of software
tutorials. *Proceedings of ESEC/FSE 2020*, 375–385. https://doi.org/10.1145/3368089.3409706 [A]

Myers, B. A. (1985). The importance of percent-done progress indicators for computer-human
interfaces. *ACM SIGCHI Bulletin* 16(4), 11–17. [A]

Noetel, M., Griffith, S., Delaney, O., Harris, N. R., Sanders, T., Parker, P., del Pozo Cruz, B.,
and Lonsdale, C. (2021). Multimedia design for learning: an overview of reviews with
meta-meta-analysis. *Review of Educational Research* 92(3), 413–454.
https://doi.org/10.3102/00346543211052329 [A]

Novick, D. G., and Ward, K. (2006). Why don't people read the manual? *Proceedings of the 24th
Annual ACM International Conference on Design of Communication*, 11–18.
https://doi.org/10.1145/1166324.1166329 [A]

Nowaczyk, R. H., and James, E. C. (1993). Applying minimal manual principles for documentation of
graphical user interfaces. *Journal of Technical Writing and Communication* 23(4), 379–388.
https://doi.org/10.2190/E899-82RT-Q7V5-ALAB [A]

Odescalchi, E. K. (1986). Documentation is the key to user success. *IEEE Transactions on
Professional Communication* PC-29(4), 16–18. https://doi.org/10.1109/TPC.1986.6448982 [A]

Palmiter, S., and Elkerton, J. (1993). Animated demonstrations for learning procedural
computer-based tasks. *Human-Computer Interaction* 8(3), 193–216.
https://doi.org/10.1207/s15327051hci0803_1 [A]

Reder, L. M., Charney, D. H., and Morgan, K. I. (1986). The role of elaborations in learning a
skill from an instructional text. *Memory & Cognition* 14(1), 64–78.
https://doi.org/10.3758/BF03209230 [A]

Rey, G. D. (2012). A review of research and a meta-analysis of the seductive detail effect.
*Educational Research Review* 7(3), 216–237. https://doi.org/10.1016/j.edurev.2012.05.003 [A]

Rieman, J. (1996). A field study of exploratory learning strategies. *ACM Transactions on
Computer-Human Interaction* 3(3), 189–218. https://doi.org/10.1145/234526.234527 [A]

Sandve, G. K., Nekrutenko, A., Taylor, J., and Hovig, E. (2013). Ten simple rules for reproducible
computational research. *PLoS Computational Biology* 9(10), e1003285.
https://doi.org/10.1371/journal.pcbi.1003285 [F]

Schneider, S., Beege, M., Nebel, S., and Rey, G. D. (2018). A meta-analysis of how signaling
affects learning with media. *Educational Research Review* 23, 1–24.
https://doi.org/10.1016/j.edurev.2017.11.001 [A]

Schroeder, N. L., and Cenkci, A. T. (2018). Spatial contiguity and spatial split-attention
effects in multimedia learning environments: a meta-analysis. *Educational Psychology Review*
30(3), 679–701. https://doi.org/10.1007/s10648-018-9435-9 [A]

Schroeder, N. L., and Cenkci, A. T. (2020). Do measures of cognitive load explain the spatial
split-attention principle in multimedia learning environments? A systematic review. *Journal of
Educational Psychology* 112(2), 254–270. https://doi.org/10.1037/edu0000372 [A]

Soderstrom, N. C., and Bjork, R. A. (2015). Learning versus performance: an integrative review.
*Perspectives on Psychological Science* 10(2), 176–199.
https://doi.org/10.1177/1745691615569000 [A]

Steehouder, M., Karreman, J., and Ummelen, N. (2000). Making sense of step-by-step procedures.
*Proceedings of IPCC/SIGDOC 2000*, 463–475. https://doi.org/10.1109/IPCC.2000.887303 [A]

Tetzlaff, L., Simonsmeier, B., Peters, T., and Brod, G. (2025). A cornerstone of adaptivity: a
meta-analysis of the expertise reversal effect. *Learning and Instruction* 98, 102142.
https://doi.org/10.1016/j.learninstruc.2025.102142 [A]

van der Meij, H. (1996). Does the manual help? An examination of the problem-solving support
offered by manuals. *IEEE Transactions on Professional Communication* 39(3), 146–156.
https://doi.org/10.1109/47.536263 [A]

van der Meij, H. (2000). The role and design of screen images in software documentation.
*Journal of Computer Assisted Learning* 16(4), 294–306.
https://doi.org/10.1046/j.1365-2729.2000.00142.x [A]

van der Meij, H., and Carroll, J. M. (1998). Principles and heuristics for designing minimalist
instruction. In J. M. Carroll (Ed.), *Minimalism Beyond the Nurnberg Funnel*, 19–53. MIT Press.
https://doi.org/10.7551/mitpress/4616.003.0003 (First published in *Technical Communication*
42(2), 1995.) [A]

van der Meij, H., and Gellevij, M. (2004). The four components of a procedure. *IEEE Transactions
on Professional Communication* 47(1), 5–14. https://doi.org/10.1109/TPC.2004.824292 [A]

van der Meij, H., and Hopfner, C. (2022). Eleven guidelines for the design of instructional
videos for software training. *Technical Communication* 69(3), 5–23.
https://doi.org/10.55177/tc786532 [A]

van der Meij, H., and van der Meij, J. (2014). A comparison of paper-based and video tutorials for
software learning. *Computers & Education* 78, 150–159.
https://doi.org/10.1016/j.compedu.2014.06.003 [A]

van Loggem, B. (2014). "Nobody reads the documentation": true or not? *Information Research*
19(4). https://informationr.net/ir/19-4/isic/isic03.html [F]

Wiedenbeck, S., Zila, P. L., and McConnell, D. S. (1995). End-user training: an empirical study
comparing on-line practice methods. *Proceedings of CHI '95*, 74–81.
https://doi.org/10.1145/223904.223914 [A]

Williams, T. R., and Farkas, D. K. (1992). Minimalism reconsidered: should we design
documentation for exploratory learning? *ACM SIGCHI Bulletin* 24(2), 41–50.
https://doi.org/10.1145/142386.142393 [F]

Wogalter, M. S., Godfrey, S. S., Fontenelle, G. A., Desaulniers, D. R., Rothstein, P. R., and
Laughery, K. R. (1987). Effectiveness of warnings. *Human Factors* 29(5), 599–612.
https://doi.org/10.1177/001872088702900509 [A]

### Practitioner sources

Diátaxis (D. Procida). Tutorials, https://diataxis.fr/tutorials/ ; how-to guides,
https://diataxis.fr/how-to-guides/ ; the difference between them,
https://diataxis.fr/tutorials-how-to/ [P]

GitHub Docs. Creating screenshots.
https://docs.github.com/en/contributing/writing-for-github-docs/creating-screenshots [P]

GitLab. Task topic type. https://docs.gitlab.com/development/documentation/topic_types/task/ [P]

Good Docs Project. How-to template, https://www.thegooddocsproject.dev/template/how-to ; tutorial
template, https://www.thegooddocsproject.dev/template/tutorial [P]

Google developer documentation style guide. Procedures, https://developers.google.com/style/procedures ;
notices, https://developers.google.com/style/notices ; images,
https://developers.google.com/style/images [P]

Microsoft Writing Style Guide. Writing step-by-step instructions.
https://learn.microsoft.com/en-us/style-guide/procedures-instructions/writing-step-by-step-instructions
[P]

Red Hat. Modular documentation reference guide, https://redhat-documentation.github.io/modular-docs/ ;
supplementary style guide, https://redhat-documentation.github.io/supplementary-style-guide/ [P]

Wayne, H. (2021). Problems with the 4doc model.
https://hillelwayne.com/post/problems-with-the-4doc-model/ [P]
