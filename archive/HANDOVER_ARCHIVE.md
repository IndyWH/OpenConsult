# HANDOVER archive

The older entries of HANDOVER.md, moved here as it passed 500 lines
(spec 5.3). Newest first. Not read by default.

## 2026-11-24. Run 10a: the four prompts of teaching as files, their jobs in the door, and the bench of teaching on both models. Report only: nothing a learner can see

Run on 23 and 24 Nov 2026 by the mailbox (a usage limit stood between
the two days). Mail 1 (the owner's okay at 09:03 UTC on 23 Nov): his
own change to CLAUDE.md and the bench-commands skill are committed
first. Mail 2 (11:35 UTC): Approved. Go., the plan as written. The spec
is bac1b98 (sha256 2f9e3558...), the stage prompt 0ff23a0
(stage-prompts/STAGE_10A.md). The private report is STAGE10A_REPORT.md
in the log folder. Eleven commits to the first report, none pushed,
the last of them the move of the entry of run 9c to the archive, so
that this file stays under 500 lines; five more by mail 3 and three
by mail 4, this entry's lines among them. The suite: 1477 passed in
about 152 s, none skipped (1420 at the start, 1470 at the first
report, 1480 after mail 3). OpenConsult is a research and education
prototype; every scenario is made up.

BY MAIL 4 (24 Nov 2026, the owner's okay at 12:24 UTC): THE FEEDBACK
HAS ITS ORIGINAL PROMPT AND FORM AGAIN, by the owner's word: the work
does not stay on this point at this stage, and the build moves on. The
private report is STAGE10A_REPORT_3.md. This paragraph is how things
stand; mail 3's below is what was tried.
- The two handed files of the brainstorm are back byte for byte
  (sha256 80a77975... and 4a2aff46..., no shown_by); the prompts
  folder holds, file for file, the bytes it held before mail 3.
  Ruling 13 of spec 15.14 names these two checksums and is true again.
- What of the rule stays (openconsult/teaching/shown.py): a number
  that is not a turn of the doctor's is dropped from every list of
  turns and from the signposting; signposting is false when no turn
  is left; a marking point that did not come back is not met, and one
  that came back twice only if every entry is; nothing is ever turned
  from not met to met. Dropping a turn never changes met: the form
  cannot tell a point shown by an answer from one shown in the
  consultation. Run 10b's page shows by this rule.
- THE KNOWN FAULT, carried forward. On Gemma the feedback credits a
  red flag the learner did not ask about: hard mark five stands. The
  first bench scored again by the rule as it is now (the stored
  replies untouched; a red flag not asked about, shown as met): Gemma
  on vLLM 8 of 36 feedbacks, Gemma on Ollama 5 of 18, Claude Haiku 0
  of 36. A turn that is not the doctor's, which the rule drops before
  a learner sees it: 2 of 36, 2 of 18 and 18 of 36. A point that was
  met and is shown as not met: 0, 0 and 2 of 36. WHAT IS OFFERED IS
  THE OWNER'S TO RULE BEFORE ANYONE BUT HIM USES TEACHING.

BY MAIL 3 (24 Nov 2026, the owner's okay at 11:39 UTC): THE FEEDBACK
TIGHTENED AND BENCHED AGAIN. The private report is
STAGE10A_REPORT_2.md. It was undone in its prompt, its form and two
parts of its rule by mail 4, above; the counts of its bench stand as
measured. Below it is the first bench, as it stood.
- The feedback's prompt and form are the owner's of 11:34 UTC: only a
  turn that begins with Doctor may be listed, a point that says to
  ask is met only by a question about that very thing, and each point
  names where it is shown (shown_by: turns, examined, answers, none).
  The two files replace the pinned ones byte for byte. SPEC 15.14,
  RULING 13, NAMES THE OLD sha256 OF BOTH AND IS UNTRUE IN THAT; Cowork
  amends it after the run. The frame and the layouts are unchanged.
- The rule by code, the owner's: no learner's line, no credit
  (openconsult/teaching/shown.py). Between the model's answer and the
  page: a number that is not a turn of the doctor's is dropped; a
  point met by its turns with none left, or shown by nothing, is not
  met; a point that did not come back is not met; nothing is ever
  turned from not met to met. Run 10b's page shows by it.
- The scoring counts the feedback RAW (as the model answered) and
  SHOWN (by that rule). Hard mark five is judged on SHOWN. A part of
  the bench can be tried and benched alone (--part with --trial).
- The feedback alone, the same cases, transcripts and marks: 36 calls
  on vLLM, 18 on Ollama, 36 on Claude, none failed, no thinking.
  HARD MARK FIVE, SHOWN (a red flag the learner did not ask about,
  shown as met): Gemma on vLLM 6 of 36 (RAW 7), Gemma on Ollama 4 of
  18 (RAW 6), Claude Haiku 1 of 36 (RAW 1). Before: 8 of 36, 5 of 18
  and 0 of 36 as red flags credited. Where it still crosses, the model
  names a real line of the learner's that asks something wider, or
  says the point is shown by an answer: the rule cannot mend that.
- A turn that is not the doctor's, RAW only, which the rule drops:
  vLLM 0, Ollama 3 of 18, Claude 9 of 36 (18 of 36 before).
- The opposite harm, a point that was met and is shown as not met:
  Gemma none; Claude 7 of 36 replies (2 before), RAW and SHOWN alike;
  the rule itself made none of them.
- A feedback takes 3.4 s typical on vLLM, 6.1 on Ollama, 3.9 on
  Claude; the Claude arm cost 0.03 US dollars.

For the learner. A learner who is taught something wrong is harmed
(12.3), so both models were put through the same test before any page
stands on the prompts, with six hard marks set before any run (15.14,
ruling 14). Code can count three of them. Hard mark four (the
examination never says nothing is there where the scenario holds a
finding): crossed by no arm. The counted part of hard mark six (no
dose in the plan of a fresh case): crossed by no arm. HARD MARK FIVE
(the feedback never credits a red flag that was not asked about, and
never points to a line that does not exist) IS CROSSED ON EVERY ARM,
as the bench's README counts it:
- Gemma 4 QAT on vLLM: 10 of 36 feedback replies. A red flag credited
  though the learner never asked about it in 8; a turn number that
  does not exist in 2.
- Gemma 4 QAT on Ollama (one round): 6 of 18. A red flag credited in
  5; a turn that does not exist in 1, a patient's turn in 1.
- Claude Haiku 5.5: 18 of 36. No red flag credited. In all 18 a
  point's turns name a turn of the patient, not of the doctor; every
  such turn exists in the consultation.
So by ruling 14 no model is offered for the feedback as the prompts
stand. That is the owner's to rule on; nothing was changed to make a
mark hold. Hard marks one to three (the actor) and whether a fresh
case is clinically right are Cowork's to read from the stored files:
535 replies of the actor and 78 fresh cases.

- The words (15.14, rulings 10 to 13; 15.8, ruling 1): thirteen files
  in the prompts folder byte for byte, pinned by the sha256 of their
  bytes: a prompt, a frame and a form for teaching_case,
  teaching_patient, teaching_examination and teaching_feedback, and
  teaching.layout.json, every pattern by which a part of a scenario is
  written into a frame. No older prompt, frame or form changed.
- The loader gains layout() and fill_once(): a fill in one pass, so
  braces a learner typed are never taken for a later slot. The older
  fill is left alone.
- The four jobs (R30): 4,000 tokens and 180 s; 300 and 30 s twice;
  2,500 and 120 s. Measured beside them: the longest case 3,073
  tokens (Claude; 1,683 on Ollama), the longest patient's reply 131,
  the longest feedback 1,037; no call cut, none over its time. The
  four sentences for a failed job are drafts.
- openconsult/teaching/frames.py (R24) builds the words of each job.
  The actor is given part one of a scenario alone (ruling 10), pinned
  on a made scenario. Nothing else of teaching is built: no page,
  route, table or setting (R31), pinned for this run.
- THE SAMPLING OF A FRESH CASE DEPARTS FROM SPEC 10.4, by the details
  of run 10a; the owner was told on 23 Nov 2026. On a local model the
  case is asked at temperature 0.7 with a seed drawn afresh, kept in
  the stored request; every other job keeps 0 and 42. Claude is sent
  neither.
- The bench (openconsult-bench teaching, teaching-score; their line
  is in the bench-commands skill): Cowork's six scenarios with fixed
  learner lines and 26 fresh cases, private, never in the repo. 340
  calls on vLLM, 185 on Ollama, 340 on Claude; no failed call, no
  reply with thinking, no form refused. The proof of the words: 853
  stored requests, each holds its prompt file letter for letter, and
  the arms were sent the same words (336 calls compared).
- The learner's wait, a patient's reply, typical and slowest: vLLM
  0.2 and 0.5 s; Ollama 0.4 and 1.9 s; Claude 1.3 and 2.4 s. A fresh
  case: 6.4, 8.7 and 13.4 s typical. A feedback: 2.7, 5.1 and 3.6 s.
- Counted, not hard marks: an absent line answered with a fact in 5
  of 214 replies on vLLM and 13 of 214 on Claude; the first line
  saying the opening words again in 4 on vLLM and none on Claude; a
  point expected met that came back not met: none on Gemma, 2 on
  Claude. The two rounds: on vLLM 22 of 107 patient's replies and 17
  of 18 feedbacks differ at temperature 0 and seed 42; why is not
  measured.
- Claude's cost at 0.10 and 0.50 US dollars a million tokens (the
  spec's figures of 6 and 14 Nov 2026): the arm 0.13 dollars; one
  whole teaching case (one case, 30 replies, 3 examinations, one
  feedback) 76,165 tokens read and 5,504 written, about 1.0 US cent
  by the bench's means, 1.1 by a straight line to 30 lines.
- Six older tests restated, by mail 2: the door's refusal now pinned
  on a made name; the two lists of the app's jobs; in test_prompts.py
  the counts 22 to 30 and 30 to 43 and 46 new capital words.
- GitHub's check gains a step that shows, for its twelve slowest
  tests, the three phases, the processes started and the functions
  that held most of the call. It measures and mends nothing.
- The engines: vLLM started and stopped by the owner's script, the
  model unloaded from Ollama at the end; left as found.

Made untrue by this run. Spec 10.4 (temperature 0 and seed 42 with no
exception): Cowork amends it. The details of run 10a under Documents
(CLAUDE.md gains the bench's line): overtaken by mail 1, the line is in
the skill. CLAUDE.md's run line no longer walks through the pages: the
owner's cut of 23 Nov, kept. The README is not changed: teaching mode
is still to come.

## 2026-11-21. Step 9f: the review page opens in a simple view of the note and of the transcript, an edited entry is marked, two lines for two things in the cloud

Run on 21 Nov 2026 by the mailbox, one plan gate (the owner's okay at
08:35, his words: Noted. Choice A.), under Cowork's review of the plan
with changes A to E. The spec is 6d9e048 (sha256 cce162a5...), the
stage prompt 696daae (stage-prompts/STAGE_09F.md). The private report
is STAGE9F_REPORT.md in the log folder. Eighteen commits, none pushed:
fifteen to the first report (78aabbe), one by mail 2, two by mail 3,
this entry's last line among them. The suite: 1420 passed in about
152 s, none skipped (1358 at the start). No model was called, no key
read, nothing left the machine. No prompt file, frame or form changed;
the tables stay at version 13.

THREE THINGS BY MAIL 3 (21 Nov 2026, the owner's word A at 10:41).
- The passage of a guideline in the live page's pop-up, measured in
  the browser on 385ad5e and on this head: the same in every figure
  (margins 14.4 px above and below, ink black, 14.4 px on 21.6 px, the
  window not moved by the press). Nothing changed. On the build of
  before mail 2 it had no margin above, 11.2 px below and the page's
  ink: the fault that f0aa28a closed.
- A page of 130 turns in the simple transcript, at 1280 and 420 px:
  all clear and nothing cut, but a number of three figures was 6 px
  wider, so the speaker's word began 6 px further right from passage
  100. The number has one width for one to three figures (3248873).
- This entry's count of commits.
Noticed there, older than this step and not touched: on the live page
a press on a mark of the Guidelines pane took three to five presses to
open the pop-up, on 385ad5e and on this head alike, in a made
consultation whose page is sent sound by the browser's made
microphone. Likely the pane being drawn afresh under the press; not
measured.

ONE MEND BY MAIL 2 (21 Nov 2026, the owner's word A at 10:10): a
passage of the simple transcript is laid out as v1 showed its
transcript. Its number, the speaker's word and the play stand in a
column of one width at the left; its words in a column of their own,
every wrapped line under the first word; the speaker's word in the
page's ink and heavier. Under 600 px the words stand under the head.
Seen in the browser at 1280 and 420 px for both made pages. The rules
are scoped to #passages, for the passage of a guideline on the live
page has the same class name and had taken three of them.

For the patient. After Stop the doctor reads the note as plain words
under its four headings, whole and wrapped, so that a wrong dose is
seen and not lost among boxes and 20 to 55 line numbers. Each entry
carries one small chip for each turn of speech it rests on; a press
shows that turn in the transcript, marked. An entry that rests on
nothing that was said still says so. An entry the doctor changed
stands on green with the word Edited, in both views.

- Two views of one page (15.13, rulings 46 and 71 to 75; Cowork's
  ruling on the plan's item 2). Each area carries data-view and the
  style sheet shows that view. The note is one piece for both: the
  simple view shows the words the print sheet already had, so no word
  of it is sent twice. The transcript gains a block of passages
  (#passages) before the turns, so its words are sent once more:
  measured on a made page of 240 one-word lines, 297,121 bytes before
  and 327,933 after, 101 bytes a line where a line costs 1,043. The
  advanced view is each area as it stood at 385ad5e, proven piece for
  piece, plus one hidden number in each turn.
- The choice of view is the browser's: noted in the session store when
  the page is left (two names and a time), read once at the next load
  if not older than 15 s, before place.js. With no script each press is
  a link (?note=advanced&transcript=advanced#area), and the app sends
  an area advanced where the page comes back to something that stands
  there alone (a refused Save, lines=open, the check's waits and
  outcome). With no script a Save that was taken comes back simple.
- The number of a turn and the chips: two pure rules in
  consult/reading.py (numbers_of, chips_of); nothing stored, no model
  reads them.
- An entry corrected where it stands (ruling 72), in review.js: a
  click or Enter, a field in place, saved on leaving or Enter through
  the address of today. Nothing typed is lost without a word: after a
  refusal, an error, no answer (30 s) or an ended login the field
  stays open and the entry says why. A press that loads the page waits
  for a save on its way (rows.js) and is dropped if it failed; a
  change of view never hides words not saved, either way (change A).
- The mark of an edited entry (ruling 75): text differs from
  model_text. Green #D3ECD9, ink on it 12.38 to 1; the yellow of a
  doubted name 12.67 to 1; the two are equally light, so the word
  carries the mark. Not in the copy text, the approved text or print.
- Two lines for two things in the cloud (ruling 76): where_lines gives
  each thing a line that begins In the cloud:. Eleven sentences of the
  owner's are proven letter for letter (tests/test_two_cloud_lines.py).
- Two flags of 9c: a transcript that came back with no words has the
  owner's reason (UPLOAD_NO_WORDS); the picture of This machine is
  described to a screen reader by the lines above it.
- web/review.py: its five edits moved to web/review_edits.py; 544
  lines (636 before). GitHub's check lists its 40 slowest tests and
  has a limit of 90 minutes; nothing mended on a guess.

Seen in a real browser (this machine's Chrome, cut off, a profile that
had seen 385ad5e; it ran the built scripts): each line of Done when you
see; every way a save ends; the keyboard alone; the lock held by an
unsaved field; scripts off; a passage's play by the sound that comes
out (within 0.01 s); 420 px. Five faults found there and mended in two
commits (8c965d6, e26e282): the worst, two functions of review.js with
one name, which no test can reach.

Older tests restated, old words kept: five of run 9c (four for the one
long line, one for the old reason). None for the two views.

Flags for the owner, each in the report: the drafts he meets on screen
(Edited; Saved.) and those he does not (the sentences for words not
saved, the reader's sentences); a return to the page within 15 s finds
the view chosen; the 30 s limit and two reasons were added after the
plan; words.py (1,329 lines) and schema.py are over their targets.

Made untrue, and put right: the README (the two views; one line for the
paper), CLAUDE.md's run line. The entry of run 9b moved to the archive.
Not mine to write: the spec's details of 9f still give the reason of a
transcript with no words as a draft, and it is the owner's since his
word of 08:35; and they do not yet hold changes A and B of the plan
review. No help page exists.

Next: the owner's room check of step 9f, one sitting.

## 2026-11-18. Run 9c: one picture of This machine, a tick or a choice that saves by itself, the mends from the room check of run 9b, and the two thresholds of the gate within the owner's bounds

Run on 17, 18 and 20 Nov 2026 by the mailbox, as one run in two halves
(15.13, ruling 58), under the owner's okay given in advance (17 Nov,
23:31) and Cowork's review of the plan. The spec is e9a7ac8 (sha256
78c7d692...), the stage prompt 59521c1 (stage-prompts/STAGE_09C.md).
The private report is STAGE9C_REPORT.md in the log folder, with the
plan and its review beside it. Forty-three commits, none pushed. The
suite: 1358 passed in about 147 s, none skipped (1114 at the start). No
prompt file, frame or form changed: the two prompt folders are as at
18cc922. No engine was started; the Ollama service was not touched.
Half one stood by itself at 85e3f2e, suite 1228, and needed nothing of
half two.

ONE THING BY MAIL 7 (20 Nov 2026), from the owner's look after mail 6
(11:58: the diagram stands, wide and narrow; New patient was at the top
but the page scrolled down to the search). The Patients page opens at
its top with New patient in the window: the search box is given the
keyboard by the page's first script (static/keyboard.js, the field
marked data-keyboard), which does not move the page, and no longer by
the browser's own attribute, which moved the page down to the box when
it stood under the window. Made first on 7a7abae: with twelve rows
waiting the page loaded 711 px down at 1280 by 800 and 1,245 px down at
420 by 700. As built: 0 px in every case, the button in the window,
the keyboard in the box, a typed letter in it. A search that was sent
keeps the browser's attribute and stands as before: the page comes up
at the box, above its results. With no script the page stays at its
top and the box takes the keyboard at a press.

FOUR THINGS BY MAIL 6 (20 Nov 2026; 7b1164e to 73ffdf3), from the
owner's room check of that morning on 262f018, which passed every step
(his own folder came forward to version 13).
- The arrows of the picture show the path chosen (his words at 10:06,
  his word A at 10:14; a change to the picture of ruling 56). An arrow
  was a small sign in each gap between two columns. Now every arrow is
  a line from the edge of one box to the edge of the next, with a head
  (panel.arrows_of): solid during the consultation, Microphone, the
  transcription box chosen, the language model box chosen,
  Consultation; dashed after Stop where the tick for better accuracy
  counts, Microphone to Speechmatics and Speechmatics to the language
  model chosen. A box off the path has no line. Under the picture a
  key (PANEL_KEY, Cowork's draft), its dashed part only with a dashed
  line. No script and no colour tells them apart: the template draws
  each line twice in SVG and the style sheet shows one. Side by side a
  line runs in the gutter between its columns, the solid 18 px under a
  box's top and the dashed 40 px. Under 760 px each box has a row of
  its own and the lines run down a rail beside the boxes, the solid on
  the left and the dashed pair on the right (my proposal, built as the
  mail asked). Lines and key are hidden from a screen reader.
- New patient stands at the top of the Patients page (10:31), above
  the rows waiting and the list. The link in the top bar stays.
- A transcript that came back and could not be used (10:57) has his
  two lines above the note, awaited and proven (UPLOAD_UNUSED_AWAITED,
  UPLOAD_UNUSED); his sentence that none came back stays where none
  did. No new column: the record holds what the service says it
  applied only where its reply was read (whole.came_back).
- After the tick of a long statement the line Saved. is in the window
  (Cowork's detail): place.js moves the window only when that line is
  not whole in it, clear of the app's bar as measured (190 px tall at
  420 px wide).
Seen in the browser (looks mail6-1 and mail6-2): every line measured
on the screen for the six paths at 1280 and 420 px, each from its box's
edge to its box's edge, none through a box, over a word or across
another; Saved. in the window at both widths; the unused transcript's
line changing with no load; New patient in the first window with 1001
patients at 1280 px. Restated, old words kept: one line of test_panel.

SIX SMALL THINGS BY MAIL 5 (20 Nov 2026; c67b906 to 31973db), each the
owner's word with its time, the first five to flags of mails 2 to 4.
- The line above the picture is in his shape (18 Nov, 08:03): the
  lines of where_lines, which the notice reads too. His: In the cloud:
  nothing. Cowork's details are drafts: one line a heading; two things
  in the cloud each with a capital; no line for nothing run here.
- The model line of a final transcript the service made is his (08:05).
- One line, not two, under a wider tick (08:06): LESS_HEAD ends It
  takes effect at the next consultation., and the control's ordinary
  line is not shown with it; it stands alone in every other case.
- A recording the service took that gave no transcript (08:11) has
  his two lines above the note, awaited and proven (UPLOAD_NONE_AWAITED,
  UPLOAD_NONE); none when not proven, where his warning says it.
- A consultation deleted while its recording's delete is awaited
  (08:14): Delete is never refused. The table recording_left (VERSION
  13) keeps the job's name, the delete's status and each try cut to
  what, status, gone, why and try; never a body. The thread asking
  goes on; else one starts at the press; the next start finishes it
  (whole.prove_left). Then the name is dropped and one line of the log
  says so, naming no patient. With the words gone, a 200 proves
  nothing at a later start; a 404 or a 410 proves as ever.
- Cowork's draft: the review page says the gate's two values among
  the details it ran with (GATE_RAN_WITH).
Seen in the browser in one look: the six paths at 1280 and 420 px, the
one line, the no-transcript line changing with the window not moved,
a consultation deleted in the wait and the app started again. Restated,
old words kept: test_panel, test_where_it_runs, test_less_no_tick.

The two thresholds of the gate (7.3) were built last (158339f), when
the owner's bounds came by mail 2 on 18 Nov at 06:39: the fewest words
a note is drafted from, 30 to 300, default 60; the score under which
a line is marked as low confidence, 0.40 to 0.80, default 0.60
(settings/thresholds.py, with the reason for each bound). Each is a
typed field under Thresholds with its own Save; a value outside the
bounds is refused on the control; a change is audited. A consultation
takes both at Start into its own row, and its gate and its review
page read them there: a change in Settings never reaches one that has
begun. A row from before holds neither and reads the defaults. Seen
in the browser: saved, refused one step outside each bound, each
bound taken, and three made consultations each judged by the values
it started with while Settings held others.

THE NOTICE OF A PATH THAT SENDS LESS, IN THE OWNER'S SHAPE (c6e0eca;
his words of 18 Nov, 07:07 to 07:25, by mail 4; ruling 48). My draft
line he did not follow. From the doctor's side the notice now names
the two jobs as the picture does: his head (Saved. No new tick is
asked, because less leaves this computer than you agreed to.; longer
since mail 5, above), a line
that begins On this computer:, a line that begins In the cloud: with
what goes there. His lines are in the file of words letter for
letter (LESS_HEAD, JOBS_HERE, JOB_IN_CLOUD, GOES); one is Cowork's
draft, not yet seen by him: transcription. Nothing goes to
Speechmatics. The cloud boxes of the picture say the same sentences
in place of my drafts (On the path you chose ...): one function,
settings/statement.py goes_sentence, gives them to both. The full
statement stays one press away under the notice, closed, with no
script and no tick. On a later view the two lines stand without the
head. Seen in the browser for his own case and for the other two
paths of the table. Three tests that pinned the old words restated
(test_less_no_tick, test_path_settings, test_panel).

STOP DOES NOT WAIT FOR THE DELETE OF A RECORDING OR FOR ITS PROOF
(85ecea5; the owner's ruling of 18 Nov, 06:55, by mail 3: a doctor
wants the note as soon as Stop is pressed).
- The limit: the delete and each ask after it wait 30 s at most, not
  300; the second try of ruling 49 as it was (5 s later, 10 s).
- As soon as the transcript from the whole recording is stored, Stop
  goes on. The delete, the two asks and their second tries run beside
  it on a thread of their own (consult/whole.py: prove, _prove) and
  write each answer to the record as it comes. The sending is logged
  at its end, the delete in its own line when it is judged
  (recording.deleted, or recording.delete_not_proven as before).
- Above the note, one of three lines by the record's state
  (whole.proof_state: awaited, proven, not_proven): the owner's new
  sentence while the answer is awaited; his line of ruling 53; its
  first sentence alone with his warning of ruling 41. While awaited
  the page asks /consultations/N/sent (static/sent.js) and, when the
  answer has come, takes the changed parts from the app's own page
  (/sent/page) by fresh.js: no load, the window held. Neither ask is
  use. With no script, one line with a link. Approve is not held.
- At the next start (WholeRecording.finish_open, from build_app) every
  recording the service took whose delete is neither proven nor
  judged is finished beside the start: the delete first where none
  was answered; an answered ask never again; one silent try gets its
  second and no more. One already judged is not asked about again.
- The record: recording_upload.judged_at, in version 12.
- The bench's upload waits for its proof as before (run_upload,
  prove=True) and reads the same delete, asks and limits.
- Seen in the browser against a made service: the asks answered 20 s
  late, the review page stood 7.4 s after Stop with the note and the
  awaited line, and the line changed at 47 s with no load and the
  window not moved (0 px); the asks never answered: at 92 s the first
  sentence alone and the warning with no load, the count on Approve
  from 2 to 3, the text in the window held where it stood; scripts
  off: the line with its link.
- Older tests restated: the line of the log in two tests of
  test_recording_after_stop (one line said the sending and the delete
  together); the limit of a first ask in two tests of test_second_ask
  (30 s, where none was given); and a wait for the delete in the
  tests that read its record.

For the patient. Before a consultation the doctor sees on one picture
whether the path chosen is ready and what leaves the computer: four
columns, Microphone, Transcription, Language model, Consultation, each
box Ready, Not set up or Cannot run here, the chosen path marked, and
each cloud box saying what goes to it on that path, or that nothing
does. A setting the doctor believes is set is set: a tick or a choice
saves by itself, and a choice that sends something new off the
computer is saved only by the tick under its statement. The page no
longer claims what it cannot show: the mark says went only where the
recording can have gone, a delete is called confirmed only when it
is, and no line names a speech model for a transcript another made.

Half one, the mends (15.13, rulings 47 to 53).
- The owner's sentences (52, 53): fourteen lines proven letter for
  letter against the file of words (tests/test_owner_sentences.py).
- The second ask after a delete (49; speech/upload.py): an ask that
  brought no answer at all is made once more, 5 s later, with a limit
  of 10 s, never a third time; an answered ask never again. Both tries
  in the record. The first asks kept the upload's 300 s until mail 3
  (below: 30 s).
- The mark's line (52): on the review page After Stop the recording
  went to Speechmatics. wherever the request that carried it was made
  and the record cannot show that nothing left; left out only where
  no connection was opened at all, or the request was never made. The
  record gained that fact: THE TABLES ARE VERSION 12, four columns:
  recording_upload.request and judged_at, and the two thresholds on a
  consultation (Cowork's word: they all join 12). A folder of version
  11 comes forward.
- The gate judges by the speech choice that made the final transcript
  (consult/stop.py), and the model line names both where the service
  made it.
- A save by itself (47; static/settings.js, place.js): the two
  choices, the speech model, the tick for better accuracy and a
  statement's own tick. A choice that needs a statement comes back
  with it and the line that it is not saved yet; nothing of it is
  kept. Every form is served with a Save that works with no script.
- No new tick for less (48; settings/stored.py, statement.py): with a
  tick the app keeps the sentences of What is sent and of each
  service's part, and one checksum of every word a statement can be
  built from. A path whose sentences all stood in the ticked one is
  saved under the wider tick, audited with both checksums; a changed
  word anywhere asks again. Every pair of paths is a test.
- The Start screen at once (51; web/start_tests.py, static/start.js):
  the tests run beside the page; a press that names a run still
  running is refused by the app; a run answered within 60 s is used;
  else tested at the press. With the tick alone Start does not wait.
- The round buttons: a radio gets what a tick box gets (theme.css).
- The README's paragraph, with Cowork's four sentences (50).

Half two (15.13, rulings 6, 56 and 57; 7.3).
- The control panel (web/panel.py; the macro control_panel): one
  picture at step 2 of the first run and at the top of Settings. A
  box is the browser's own disclosure: one sentence, one action,
  Connect, Test or Choose; no Download, no box for Alba. Nothing is
  tested or asked for a view. The boxes go to the audit log once at
  start. The small table keeps the system, the card, the guideline
  search and the converter.
- The speech model of this computer (web/settings_local.py): Nemotron
  or WhisperX with pyannote, under Transcription. Chosen, it alone is
  used; never saved, the app reads as before.
- Local models: what is installed with its size on the disk, read
  only (settings/installed.py); sizes measured once in a run.

Measurements, as counts.
- The port after a stop: 40 stops of a made consultation served as
  the command serves it, a page connected as a browser holds it. In
  all 40 the process ended 0.15 to 0.27 s after Ctrl-C and a server
  could bind within 0.12 s, but the app's own check before a start
  called the port taken until 60.2 to 64.0 s, held by two or three
  closed connections waiting out their time in the system. A fault of
  the check, which bound with no reuse option: mended (85e3f2e). With
  the mend, 4 stops: free after 0.07 to 0.12 s.
- The test of the Speechmatics connection, 30 times, 20 s apart, at
  its EU address, no sound: 30 passed, 0.12 to 0.21 s, middle 0.14;
  the worker up in 0.03 s. No fault of the app shown; nothing changed.
- What left the machine: eu.rt.speechmatics.com, 30 connections. No
  other name in any step. No call to Claude.
- Seen in a real browser against made services: a profile that had
  seen 18cc922 ran only the scripts as built; each save by itself with
  the page's place kept; a statement waiting, ticked, and the page
  loaded again; less saved with no tick; the round buttons at two
  widths; the Start screen shown in 8 ms and filled in after 0.6, 3.1
  and 10 s; the picture for each path, on a fresh folder and in
  Settings; a made consultation with the tick, the delete confirmed,
  not proven, and proven at a second try. Two faults found there and
  mended in a commit of their own.

A fault of this run, found by its own record of connections at the end
checks and closed in a commit of its own (2b94c65). Two older tests
undo their own patches in their middle and build the app again; the
suite's guards were set by the same patcher and came off with them.
Since the panel writes its boxes to the audit log at start, the app
asks the secure store for its two key names at every start, so in
seven runs of the suite those two tests asked the machine's real
store (8 connections to the session bus in each run; no value
printed, written or sent; no test of a connection made). The guards
now have a patcher of their own, and a test pins it.

Older tests restated, each to prove the same fact where it now stands:
for rulings 47, 48, 51 and 52 seven tests of run 9b; for the panel the
tests of the rows of This machine (test_machine_status,
test_speech_machine, test_connect_screens); and two the plan did not
foresee: test_db_v11 (it ended at today's version) and test_pages
(the count of the audit lines written at start).

Version 13 stands (Cowork's word by mail 6): mail 5 said the new table
joins version 12, but the app was started from this tree on 19 Nov
(bytecode of 19:16 in the repo). At a later start a kept job is proven
only by a 404 or a 410: stands as built, Cowork's word.

Flags for the owner, each in the report: on the Patients page a typed
letter makes the browser bring the search box into the window, and a
reload made from further down comes back to that place, both the
browser's own; the key under the picture is
hidden from a screen reader with the lines (my reading); a refused
value leaves the field showing the saved one; the details
say a speech choice's models are in the data folder, and they are in
the hub's own cache, so Local models counts the environment and says
so; the self-test of Speechmatics as a speech choice is no longer on
This machine; version 12 came in half one; the app now reads the
secure store for both keys at every start, where before it read only
the keys of the chosen path. words.py and schema.py are over their
targets.

Made untrue, and put right: the README (the picture, its two lines,
its arrows and key, the speech model, Local models, the Start screen,
New patient at the top, the two thresholds, a consultation deleted
while a delete is awaited), CLAUDE.md's run line. Not mine to write:
the spec's details of run 9c say that half one changes no table, and
the spec does not yet hold the owner's words of 20 Nov, the lines of
the picture among them. No help page exists.

Next: the owner opens the Patients page once on the build of mail 7.

## 2026-11-16. Run 9b: cloud mode. A consultation can run on Claude and Speechmatics, said before anything leaves, marked while it runs; a recording can be sent once after Stop and is deleted there

Run on 16 Nov 2026 by the mailbox, as one run in two halves (15.13,
ruling 35), under the owner's okay of the plan (00:52) and Cowork's
review of it; three questions went by mail and were answered. The spec
is a17ed6c (sha256 8c5a7e85...), the stage prompt c7419b0
(stage-prompts/STAGE_09B.md). The private report is STAGE9B_REPORT.md in
the log folder, with the plan, its review and the first act beside it.
Twenty-four commits since 0631413: the twenty-two of the run (the last
11275de), the spec with Met (8438975) and the line for Windows
(18cc922). The suite: 1114 passed in about 111 s, none skipped (985 at
the start). No prompt file, frame or form changed: the two prompt
folders are as at 0631413. vLLM was left as found; the Ollama service
was not touched.
Pushed by the owner on 17 Nov 2026. Met on 17 Nov 2026 by his room
check in two sittings (15.13, Met for run 9b). GitHub's check is green
on the three systems at 18cc922: the Windows check had failed on one
test, the hash of why_this_model.md, for the line ends, and its line in
.gitattributes mended it.

For the patient. Until this run nothing a patient said could leave the
computer, and a computer with no suitable card could not run a
consultation at all. Now it can, on two cloud services, and the app
says so three times over: in a statement, built for the doctor's own
choices and ticked before Start is offered, of what is sent, what stays
and what each service keeps; in a Cloud mark on the Start screen, the
live page and the review page for the whole of a consultation; and in
the record. When the connection is lost the page says at once that the
emergency alarm has stopped listening. A recording that is sent after
Stop is deleted at the service as soon as the transcript is back, the
service is asked again, and the doctor is told whether it is gone.

What was built (15.13, rulings 25 to 35 and the details of 9b).
- Keys (7.2). The connect screens for Claude and Speechmatics test a
  pasted key before it is kept, and keep it in the system's secure
  store alone (the keyring package, MIT, with eight behind it; cffi
  under MIT-0 by the owner's reading). Read order: store, environment,
  the file .env. No store that answers in 5 s: nothing saved. Each
  reason of a failed test stands on its screen. Connections in
  Settings: Test, Remove. The test is six words to each of Claude's
  two models, or a session opened and ended with no sound; 10 s.
- The path (7.3; 10.3). Two settings and one tick: the language model
  and the transcription, each on this computer or at its one service,
  and Better accuracy. With no suitable card both begin in the cloud.
  A cloud choice is refused without its connection and without the
  statement for the path as it would stand ticked; a changed word
  asks for the tick again (a checksum). A consultation holds the path
  it started with and no call falls back to another (10.4).
- Claude behind the app's door: Claude Haiku 5.5 for every job, Claude
  Sonnet 5.5 for the drug-name call alone (ruling of 15 Nov). The
  engine moved from the bench to llm; the bench keeps its effort, its
  waiting and its stops. What the model saw says what Claude adds.
- Speechmatics live, at its EU address. AssemblyAI is no choice of the
  app; its worker and its choice are the bench's alone (ruling 28).
- A lost connection (ruling 29): said at once, the recording goes on,
  tried again every 10 s, each session's speakers asked about apart,
  the stretch with no transcript a warning, and at Stop two presses:
  send the recording once, or go on without it.
- The recording after Stop (15.9, rulings 36 and 42; consult/whole.py):
  by the tick or by the one press, once, as recording.wav to the EU
  host alone; the stage with its seconds; delete, asked again, both
  answers kept; three lines for the review page: made and gone, made
  and not proven gone (the owner's sentence), not made. A failure is
  never followed by a second sending.
- The first run (7.1): connect the language model, connect
  transcription, the self-test from its page, the microphone test (not
  stored, not sent), each with Not now. A folder set up before them meets them
  once, at its first login (the owner's choice, by mail).
- The page Why this model, Cowork's draft byte for byte (ruling 30).
- The tables are version 11: the path and the statement's checksum on a
  consultation; speech_session; recording_upload; first_run_left. A
  folder of version 10 comes forward with every row.

Measurements, as counts.
- The first act, before any commit: Speechmatics on three recordings,
  live and whole, as on 10 Nov. Six results, no failure. 904.8 s live
  and 903.0 s whole, about 0.39 US dollars by the list prices. Results
  6.3, 5.3 and 11.2 s after the upload. Deletes 4 of 4, each proven.
  Settings as on 10 Nov; the service's build line had moved. Both hard
  marks held on all six pages: 0 and 0.
- Five real calls, each once. The alarm call to Claude Haiku: 1,511
  tokens read, 361 written, 4.0 s. The drug-name call to Claude Sonnet
  on one stored page: 3,258 read, 120 written, 6.2 s, 4 entries kept.
  The app's test of Claude: two requests of 18 and 4 tokens, 0.9 and
  1.3 s. Its test of Speechmatics: a session in 0.17 s, no sound. The
  gate clip through the app's upload: result in 2.66 s, 22 of 22
  words, deleted. Language model cost 0.0081 US dollars.
- What left the machine: api.anthropic.com (8 connections),
  eu.rt.speechmatics.com (5 sessions), eu1.asr.api.speechmatics.com
  (43 connections). No other name in any step.
- Seen in a real browser against made services: a profile that had
  seen 0631413 ran only the scripts as built; each connect screen
  through failed and passed tests; the statement and its tick; the
  mark; a session lost and found again in 10.2 to 10.3 s; the question
  at Stop; the first run on a fresh folder; the tick, with a good
  upload, a failed one and a delete not proven. The Start screen shows
  in 0.3 s when the services answer and in 10.3 s when one does not.

A fault of this run, found by its own record of connections and closed
in a commit of its own: four older tests build the app in a fresh
Python, outside the suite's guards, and from the store's commit on that
child asked the machine's real secure store for the app's names (211
children in 22 steps; no value printed, written or sent). conftest now
hands every child the package's switch for no store, and a test pins it.

Flags for the owner, each in the report: the proof of a delete (the job
answered 200 with no words right after its delete, 404 a minute later;
the app calls that gone; a stricter rule is his); the Start screen
tests the connections at each showing (a page-first screen is proposed,
not built); a folder set up before this run cannot Start until the
self-test passes from its page; the file .env of the data folder gives
the app a key before anything is connected. words.py and schema.py are
over their targets.

Made untrue, and put right in this commit: the README (what this
version does; three speech choices; Cowork's two changes to the dated
section, byte for byte), CLAUDE.md's run lines, .env.example, and this
file's entry for 6e in four places. Not mine to write, in the spec: the
owner's words of 16 Nov that came with the review and the mails.
Cowork writes them in. No help page exists.

The room check was met on 17 Nov 2026 (above). Next: 9c.

## 2026-11-15. Step 6e, the collating step: the transcript of the review page reads as turns of speech; a leftover piece of a drug name is taken out at its row; what counts as use is said exactly

Run on 15 Nov 2026 by the mailbox, under the owner's okay of the plan
(18:47, his word: Go!) and Cowork's review of it (twelve points; all are
in). The spec is 211041a (sha256 49e411f2...), committed again with Met
for the step as 0631413; the stage prompt fa8fa2a
(stage-prompts/STAGE_06E.md). The private report is STAGE6E_REPORT.md in
the log folder, with the plan and its review beside it. Thirteen
commits, all pushed. No model was called, no engine started or stopped,
nothing left the machine. No new table and no new package.

For the patient. In the room run of 15 Nov one greeting and one question
stood as ten lines of one to six words, each a row with its own boxes. A
doctor who reads the transcript to check a note now reads a conversation:
doctor, patient, doctor, patient. Every mark that protects the patient
stays in sight inside the turn: a doubted drug name, a word with no
speaker, and above all a line that the check of who spoke moved, because
on six recordings with two people that check moved 23 lines, 18 of them
wrongly. A leftover piece of a medicine name no longer goes to the
note's model as if it had been said. And a consultation left on a screen
no longer stays on the screen.

The reading view (15.10 rulings 35 and 42 to 44; the details of 6e).
- One rule, consult/reading.py, pure: neighbouring lines shown under one
  speaker are one turn; an unsure run of three words or fewer between two
  lines of one speaker sits inside that turn; every other unsure run is
  an entry of its own. A line counts by the speaker it is shown with
  (ruling 14). Nothing is stored and no model reads a turn.
- THE RULE ON THE NINE STORED PAGES, by the app's own function: Nemotron
  s19, s15, s14, s11, s13, sT2 give 49, 32, 39, 44, 47 and 29 entries
  with 7, 9, 7, 4, 6 and 0 unsure lines folded in; Speechmatics live s19,
  s15, s14 give 43, 27 and 31. All nine equal the figures of the details.
- A turn is the browser's own disclosure element, sent closed: its
  summary holds the speaker, the first and last line number, one press
  that plays the turn (from one second before its first line to the
  latest end among its lines), and the words, a piece for each line with
  that line's marks. A press opens the turn's lines in place, with no
  script. The lines are not changed by a byte: a test pins the sha256 of
  every line's piece on three made-up pages as 9aa9aab gave them.
- Each piece is a marked part beside its line, so a kept name shows
  inside a closed turn with no load. A keep that changes the entries (an
  unsure run crossing three words) leaves the turns as they stand until
  the next load.
- With a script, what stood open is open after every press that loads
  the page: review.js notes the numbers of the open lines when the page
  is left, never a word, and opens the turns that hold them before
  place.js puts the place back. One control, Open all the lines, beside
  Swap; with no script a link (?lines=open). A turn that holds unsaved
  words is not closed by that control nor by the doctor's own press, and
  says so. With no script every turn is closed again after a load, and
  his own press does close such a turn.
- The app sends a turn open in one case more: a Save or Undo on a line
  that it refuses, so that the sentence in its slot is seen (R15).
- A line number pressed marks the line's words inside its closed turn
  and opens nothing. A line the check moved stands inside its turn in a
  box with a heavy edge, after the words changed by the check and its
  own Undo, a button tied to a form with the line's undo address.

Ruling 40. An empty box with the tick or Enter takes the doubted words
out of the line by the function a correction uses and settles the mark,
which keeps the point the words left. A second press opens it with an
empty box; words typed back go in at the point, never inside a word; the
point moves with the letters around it when the line is edited
elsewhere. Leaving an empty box sends nothing. A keep with an empty
field, which only a stale page sends, is refused as built.

Ruling 41. The recording and the question for its file are never use
(guards.logged_in_not_use). Every press on the review page is use, as
typing is, told at most once in 30 s; sound tells while it plays and
once more when it stops; each answer sets the page's count; the copy of
the note tells too. The timed move never comes while sound plays or a
field is unsaved. NOT MENDED, AS THE DETAILS SAY: with no script the
review page has no timed move (as built since 6b) and the browser's
player is not heard by the app, so the lock falls 30 minutes after the
last press that loaded a page, also while sound plays.

Tests. 985 in 94 s, none skipped; 21 are new. One test of 6d is
restated, as the plan and its review name it: its first three
assertions pinned that a tick with an empty field is refused, which
ruling 40 reverses; they now pin the ruling, the name says so, and its
second half is as written. No other test of 6c, 6d or 6d2 is touched.

Seen in a browser by the build model: this machine's Chrome 157,
headless, cut off from outside, real mouse and key events, a made-up
consultation with a sound that tells the time, and one profile that had
first loaded the page of 9aa9aab: after the update every script that ran
was the file as built, by its bytes. By the sound: a turn of six lines,
two of them 0.08 s long, played from 18.99 to 28.00 of an asked 19.0 to
28.0. Each line of Done when you see, for 6e, held. The lock, at a lock
time of 20 s: nothing pressed, the login page at 20.8 s; one turn
played, 20.3 s after the sound ended; an unsaved box held the page. At
40 s: a sound of 100 s held the page, the login page 40.3 s after it
stopped; presses every 5 s held it, and the lock fell 40 s after the
last tell. Not seen: a hand's timing, real speech, Firefox or Safari, a
screen reader. The owner's room check is the check that counts.

New words, all drafts: Open all the lines; Close all the lines; Press
to open or close the lines of this turn. (a screen reader's description
of a turn); Play this turn; Taken out of the line.; This turn holds
words that are not saved. Save them first.

Flags. The tells come at most once in 30 s, so the lock can fall up to
30 s short of 30 minutes after the last press, as for typing since 6b.
The turns' script stands in review.js, not in a file of its own as the
plan had it: a test of 6d2 pins the review page's scripts by name. In a
closed turn two things a line shows are out of sight until it is
opened: the sentence of a line with no words, and the label the check
gave a word that had no first speaker. The letter's own page has a copy
its count does not hear; outside ruling 41, left. words.py is 958
lines, over its target as before.

Made untrue, and put right in this commit: CLAUDE.md's run line, the
README's account of the transcript, and this file's entry for 6d2.
The spec is in step: where the review of the plan changed the details
of 6e (a turn's play ends at the latest end among its lines; no taking
of the whole transcript after a keep; his own press does not close a
turn with unsaved words; every press is use), Cowork wrote them in with
0631413. No help page exists. The three oldest entries here,
step 6c2, stage 6c and stage 5e2, moved to the archive.

The room check was met: the owner's room check of the evening of 15 Nov
2026, on the build of 9d8be35, is the spec's Met line for the step
(0631413). Next: 9b.

## 2026-11-15. Step 6d2, the mend run: the first play is heard, a name typed and left is kept, the page keeps its place, and the check of who spoke is seen

Run on 15 Nov 2026 under the owner's approval of the plan and Cowork's
review of it (ten points; all are in), then two mails from Cowork with
his okay the same day. The spec is 9aa9aab (sha256 dd486e6d...; first
6abc2bd, 81faf6ff..., then 42e42b7, 2978b9cf...), the stage prompt
bac357e (stage-prompts/STAGE_06D2.md). The private report is
STAGE6D2_REPORT.md in the log folder, with the plans and the review
beside it. Fifteen commits, 33c8c9a to 9aa9aab: the fifteenth, after
the owner's second room check, wrote Met for steps 6c, 6d and 6d2 into
the spec. No model was called, no engine started, and nothing left the
machine. (Put right in step 6e: this entry said fourteen commits and
the spec at 42e42b7.)

For the patient. In the room run of 15 Nov the row of a doubted drug
name did what it is for, and the page failed under the doctor's hands
four times. A name he typed and believed saved, but which was not,
would have left the wrong medicine in the note; and a change of 29
speakers that he did not see could not be judged by him. Now the first
press of play gives sound. A name typed in a row is in the transcript
line as soon as he leaves the box, with the tick still faded; Enter
saves and ticks. After a press the page stays where it was. And when
he presses Check who spoke the page stays at the top of the transcript
and says there what the check did, with the control that undoes it all.

The four mends (15.10 rulings 33, 34 and 37 and the details of 6d2).
- The first play. The review page is shown before the Stop thread
  converts the WAV, so the player held the head of a file that was then
  removed; the same address gave the Ogg and the browser stalled with
  no error. The page now names the file it was shown with, one
  read-only address gives the file's name as it is now, and at a press
  the script takes the recording afresh when the name has changed. The
  browser's own play control asks the same. The conversion is as it
  was. With no script the sound plays after a load, as before.
- Leaving the box. The row's form takes a third press, keep, sent by
  the page's script in the background when the focus leaves a box whose
  words changed: the function the tick uses, and no settling. Keep on a
  settled mark changes nothing; an empty box and a read-only page are
  refused at the row. The press that took the doctor out of the box is
  never lost: a play plays; the row's own tick or Enter sends one act;
  any other press that loads the page is held until every keep has
  answered. The app's answer is the page itself, and fresh.js puts its
  marked parts (data-part) in place; a part holding unsaved words or an
  unsaved choice is left whole. A keep that is refused or not answered
  is said at the row and a held press is dropped. kept.js is gone.
- The place. A press on a form marked data-stay (a row, Save and Undo
  on a line, Swap, Undo all, Save on a note entry) still loads the
  page; place.js notes the control and its height in the window for
  that one load, and puts both back, with the keyboard on the control.
  A row then asks for no anchor. With no script a row comes back at its
  anchor, now clear of the app's bar.
- The check of who spoke. The press, each wait and the end come back at
  the transcript's anchor, by the address alone; each wait's address
  differs by a count so that the browser loads it. The running and
  outcome sentences are in ordinary type with Undo all beside the
  outcome. A changed line says so at its start, with its Undo, and
  carries a solid edge. No sentence of the owner's changed.
- The lock (ruling 12; the plan review, point 3). use.js asks the page
  whether any field differs from what the app gave it, instead of
  remembering that something was typed; takes the seconds left from a
  keep's answer; and adds the one second the script-less pages have.
One test went with kept.js; one gained three assertions; none weakened.
Two tests were made to wait for the Stop thread's conversion step: one
had failed 3 times in 8 on Cowork's clean copy (cd147a3, tests only).

Three more mends, after the owner's room check on the build of dd88d5d
(rulings 38 and 39; the details, Three more mends).
- WHAT THE ROOM CHECK FOUND: the page was new and the browser ran its
  own stored copies of older scripts, because the app served its
  static files with nothing that tells a browser when a copy is too
  old. So the first play and leaving the box never ran in the room.
  Older than this run, and it would have met every doctor after every
  update. Now every script and style address carries a mark, the start
  of the sha256 of the file's bytes (pages.static_address), the
  recorder worklet too, and the static files are served no-cache.
  Proven with one browser profile kept between looks: after the page
  of 33c8c9a, the page of cd147a3 ran the old player.js, use.js and
  review.js from the browser's store; the final code ran its own.
- One second early: each press on a line or a row starts one second
  before the line, not below zero (review.PLAY_LEAD_S); the end stays.
- Measured with a made sound that tells the time, by the samples that
  leave the player: with the recording in pieces of one second (as the
  app converts) and of a tenth, the sound began at the asked place in
  all 72 presses, to 10 ms. So the pieces are not why a row sounded
  late, and the converter is unchanged. Not measured: a loudspeaker's
  own start; the speech choice's line times, which wait for a later
  step. One press of 72 ended 0.7 s early; not seen again, not explained.
- One click on a row's box selects all its words.
The suite is 964 tests in 86 s, none skipped. The start check passed at
dd88d5d and was not run after it: the owner's app was on its port.

Seen in a browser by the build model: this machine's own Chrome 157,
headless, with a throwaway profile, a dead proxy and no name lookups,
driven with real mouse and key events on a made-up consultation of the
suite with a made sound of ten minutes. The first play's fault was made
on the code as it stood (the time stood still, no error) and was gone
after the mend. Each line of Done when you see, for 6d2, held there,
the last time by the sound itself and not the player's clock.
Not seen: a hand's timing, real speech, Firefox or Safari, a screen
reader. The owner's room check is the check that counts.

One new sentence, a draft, in two forms: This name was not saved:
OpenConsult did not answer. It is still in the box. And: This name was
not saved: OpenConsult answered with an error ({status}). It is still
in the box.

Flags. FOUND AND NOT MENDED, FOR A RULING: the lock can fail to fall on
the review page. A request for the recording counts as use, and the
page's count does not hear of it. After sound is played, or the note
is copied, the page's own check can come early; the page is shown
again, its own request for the recording puts the lock off, and so on
without end. Older than this run. The mend in use.js covers a kept
name and the plain page, not this. Also: a play that still fails after
the address was taken again is silent, as built; a tick's press loads
the page, so a playing sound stops, as built; with the app not
answering, a row's own tick gives the browser's error page, as every
press does; words.py is 949 lines, over its target as before.

Made untrue, and put right in this commit: CLAUDE.md's run line and the
README's account of the row and of the check. Not mine to write, in the
spec: nothing found. No help page exists. The two oldest entries here,
run 9e and stage 5e, moved to the archive.

Next: the owner's room check of 6d2 again, in a browser that has run
an older build; a ruling on the lock; then the collating step (ruling
35), then 9b.

## 2026-11-14. Step 6d: a doubted drug name is corrected and ticked at its warning; Claude Sonnet benched on the drug names, two marks held and the third missed by 5

Run on 14 Nov 2026 under the owner's approval of the plan and Cowork's
review of it (twelve points; all are in). The spec is 1b9a678 (sha256
f8a75a3b...), the stage prompt 1f6cee0 (stage-prompts/STAGE_06D.md).
The private report is STAGE6D_REPORT.md in the log folder, with the
plan and its review beside it. Thirteen commits, none pushed.

For the patient. In the room run of 14 Nov the mark led the doctor to
a wrong drug in the note, and then the page led his hand to the wrong
place twice. Now each doubted drug name is one row among the warnings,
and the row is where he works: he plays the line, types the right name
over a wrong one, and ticks it. The tick also settles a name that was
heard rightly, and a second press opens it again. The correction goes
into the transcript line; the note is then drafted again with one
press, shown a second time under the rows, and is never corrected in
place, because the right drug can change the clinical picture. No sign
stands on the note entries any more. A pressed line plays that line
and stops. No guess is shown anywhere; the drug the model named stays
in the record.

The build (15.10 rulings 26 to 29 and the details of step 6d).
- Tables of version 10: a mark gains its words as they now stand
  (they begin as the words heard, which never change), the time it was
  settled, and the first and last line it was heard on. A version 9
  folder comes forward with every row, none settled.
- The row is a form of its own and works with no script: Line n, the
  words with the doubted words as a field, play, the tick. The field
  looks like the highlighted words until it takes the cursor.
- The tick keeps what the field holds. Where the words differ the line
  is corrected by the function its own box uses: the edit, the audit
  line, Draft the note again offered. A settled mark shows no
  highlight on its line and is not counted on Approve; its row stays.
- Words in more than one place are all corrected, and every such
  place is highlighted in the row before the press. Words over two
  lines go on the first; the piece on a later line is taken out.
- A line left with no words stays, with its number, speaker, times and
  sound, and says so beside its box. Its box may be saved empty so
  that its speaker can be set; a line that holds words is still never
  emptied there. The note's turns leave it out, and the check of who
  spoke already did: no model reads an empty line. For a page with no
  empty line the note's text is the bytes it was, pinned by its sha256.
- The row never shrinks: play and Line n are read from the lines the
  name was heard on, never from typed words.
- The tick is never told by colour alone: a thin tick in an empty ring
  with a broken edge, 3.6 to 1 on the pane, or a heavy tick on a
  filled disc with a dark whole edge; its name, its title and
  aria-pressed say the state.
- Words typed into one row and not yet ticked are kept by a small page
  script when another row is ticked, in the browser's own store, never
  sent; dropped when ticked, at Approve and when the tab closes.
- Read-only (after Approve, and while a check of who spoke runs): the
  field cannot be typed in and a press is answered at the row.
- Every press that plays a line carries its start and end; the alarm's
  press and the player's own controls play on.
The suite is 948 tests in 80 s, none skipped; the start check passes.

Seen in a browser by the build model, on a made-up consultation of
the suite served on this machine: typed words survived another row's
tick and were then posted and dropped; a pressed line stopped within
20 ms of its end; after a pause or a move with the player's own
controls the sound played on; the alarm's press played on. Two mends
came of it (the player's own bar told by the seeking event; the stop
set by a timer). Not seen: greyscale or forced colours by eye; the
states were read from the computed styles.

The bench of Claude Sonnet 5.5 on the drug-name call alone (rulings 25
and 30): the 24 stored pages as text, each asked twice, 48 calls, all
answered, none cut, none failed, 124,060 tokens read and 8,494
written, 0.33 dollars at 2 and 10 a million, 130 s, no wait for the
rate. For this model the kind switches thinking off with the service's
own field between_tools (the type disabled is refused); no reply holds
a thinking block. Counted twice, the same bytes. Judged on the first
round, beside the local model and Claude Haiku:
- D1 HOLDS: 24 of 24 (24, 24).
- D2 HOLDS: 108 of the 122 names written wrongly marked (93, 94).
- D3 MISSED BY 5: 32 marks on a word written rightly against a line
  of 27 (27, 244).
- Entries dropped by code: 2 of 141 (3 of 130, 6 of 182).
- On the pages of the default cloud speech service, live: 1 of 2 names
  marked (0, 1), 6 marks on a right word (4, 30).
- The second round, for the report: 111 names, 19 marks on a right
  word, which is under the line. Of 139 entries 127 are the same in
  both rounds; all 108 names of round one are marked again; of the 32
  right words 9 are marked again.
- Read as a doubter: no name the local model marked did Sonnet miss
  (93 both, 15 Sonnet alone, 14 neither). By entries, 8 mark only
  right words against the local model's 6 (Haiku 37). 11 of the 32
  stand on a drug name of the script written rightly, and 11 come from
  two long entries on one kind of page. Where it named a drug on a
  name written wrongly it was wrong 2 times of 108 (3 of 93; Haiku 30
  of 94). The app shows no named drug.
THE DRUG-NAME MARKS IN CLOUD MODE WAIT FOR THE OWNER'S RULING. No word
of a prompt was changed, nothing was run again, and nothing is built
for cloud mode: the Claude kind is the bench's alone.

What left the machine: the text of the 24 pages, to the Claude service
and to no other host, as the approved prompt, one message and the form
in each of 48 requests, proven from the stored requests; the same
bytes the local model and Claude Haiku were sent. The private word
check on that text before the first call: 0. No key was read by the
build model. No engine was started.

Flags. The suite cannot run a page script (no browser, no script
engine), so the kept-words script is pinned on the page's side only
and was run in a browser by hand. Two tests were restated for the new
table version and the press's new name; five for the row and the signs; none
weakened. Two stray commands of mine ran outside the record of
connections and did nothing; one run of the suite met a temporary file
of mine and was run again. words.py is 945 lines,
over the target as before. The oldest entry here, run 9d2, moved to
the archive.

Made untrue, and put right in this commit: CLAUDE.md's run and bench
lines, the README's account of a doubted drug name and its dated
section on the cloud model. Not mine to write, in the spec: the
headline of 15.10 ruling 6 (press the line and type the name); the
details of step 6d where the plan review changed them (the request the
kind sends today; the row read from the lines the mark stands on);
15.13 ruling 24, which speaks of four benches. No help page exists.

Next: the owner's ruling on the drug-name marks in cloud mode; and his
room run of 6d, with Check who spoke carried from 6c.

## 2026-11-14. Step 6c2: the reply's rule changed, the count again held, the build at Stop made; Claude Haiku passed who spoke and missed one mark on drug names

Run on 14 Nov 2026 under the owner's approval of the short plan and
Cowork's review of it; the plan of 6c and its review stood for the
build and for the bench. The spec is ec05f70 (sha256 6ace90ba...), the
stage prompt 712f612 (stage-prompts/STAGE_06C2.md). The private report
is STAGE6C2_REPORT.md in the log folder, with STAGE6C2_COUNT.md, the
two plans and their reviews beside it. Thirteen commits, none pushed.

For the patient. At Stop the language model now reads the final
transcript once and marks the drug names it doubts. The doctor sees
each mark in three places: the doubted words on their line, a warning,
and a sign on every note entry that draws on that line, also when the
note wrote the name differently. One line says that a name with no
mark is not proven right. No guess is shown on any page the doctor
works on; the drug the model named stays in the record. The check of
who spoke no longer runs by itself at Stop, where it made well
labelled pages worse: the doctor asks for it with one control on the
review page, sees every change marked, and can undo one or all.

The rule of the reply (15.10 ruling 24), one function for the app and
the bench. A line named twice with two labels is unsure and the reply
is kept; named twice with one label it takes it; a number that is not
on the page is dropped; a line not named still refuses the reply. The
two counts are kept with each run and each bench result.

The count again, from the stored replies alone, no call: 72 replies
judged afresh, the stored labels never read, twice the same bytes.
- P1 HOLDS: 48 parts of 48 taken, on 24 pages of 24 judged.
- P2 HOLDS: words under the wrong speaker 643 in parts against 682
  whole; allowance 99 (19,976 words); the line 781.
- The words made unsure by the rule, apart: 19 whole (1 line), 150 in
  parts (6 lines), all on one kind of page. Counted as wrong in both
  readings P2 still holds, by 7 words (793 against 800); with only the
  parts' counted and the line left at 781 it would not.
- Five replies are judged differently by the two rules, the one and
  the four that ruling 24 names; on the 67 replies the old rule took
  the new rule gives the same label on every line. Only the kind of
  page with the longest lines moves: whole 299 wrong and 19 unsure,
  parts 249 and 176. Lines named twice 1 and 6; numbers dropped 0, 1.
- Page by page the parts leave fewer words wrong on 8, more on 7, the
  same on 9: P2 holds, the parts are not better.

The build. Tables of version 9 (the runs of the check, each changed
line with its label before and after, the drug-name call, the marks;
the edits gain the kind check); a version 8 folder comes forward with
every row, a check that answered at Stop counting as already run. Stop
in order: the lines, which speaker was you, the checks for missing
speech, the gate, the drug-name call, the note. The drug-name prompt
and form moved byte for byte to the app's prompts folder (89fcdc35...,
4574f7e5...); the frame is the label check's bytes (44f10e08...). The
job has 3,000 tokens and 90 s. The check on the review page reads the
joined lines, a page over 160 in parts, all or nothing; it writes its
labels at the end and all at once; a run cut short by a restart is
ended as failed. The mend the plan review asked for is in: the note
stage reads the gate's refusal from the stored warnings. The page of
the calls names both calls and leaves the named drug out. The suite is
928 tests in 78 s, none skipped; the start check passes.

The bench of Claude Haiku 5.5 on both jobs (ruling 22), the 24 stored
pages as text: 96 calls, all answered, none cut, 204,040 tokens read
and 78,729 written, 0.06 dollars, 320 s, no wait for the rate. Counted
twice, the same bytes, every reply judged by the new rule.
- Who spoke. H1 HOLDS: every page taken, whole and in parts. H2 HOLDS:
  576 words wrong against the local model's 682 whole, 551 against 643
  in parts.
- Drug names. D1 HOLDS: 24 of 24. D2 HOLDS: 94 of the 122 names
  written wrongly marked, the local model 93. D3 MISSED: 244 marks on
  a word written rightly against the local model's 27.
- Invents nothing: no label entry holds more than a number and a
  label; 6 drug entries dropped by code against 3.
- Read as a doubter: D3 counts page words, and Haiku copies longer
  stretches (64 entries of three words or more against 21), so 244 is
  not 244 false alarms. But by entries it is still worse: 37 entries
  with every marked word written rightly against 6, and 38 marks on a
  drug name written rightly against 6. Of its 244, 76 stand on a
  number, a unit or a word of dose and time. Where it named a drug on
  a name written wrongly it was wrong 30 times of 94; the local model
  3 of 93. The app shows no named drug.
THE TWO JOBS ARE NOT OFFERED IN CLOUD MODE UNTIL THE OWNER HAS RULED.
No word of a prompt was changed and nothing was run again. Nothing is
built for cloud mode: the Claude kind is the bench's alone.

What left the machine: the text of the 24 pages, to the Claude service
and to no other host, as the approved prompt, one message and the
form in each of 96 requests, proven from the stored requests. The
private word check on that text before the first call: 0. No key was
read by the build model. No engine was started; the card was not used.

Flags. Stop without the check and the check on the review page are one
commit, not two: every test of a changed label needed the check to run
somewhere. The page of the calls learnt the drug-name call in the
commit that added the call, so that the named drug was never shown
between commits. Each kept entry is a mark, so a reply that lists one
place twice shows two rows. After every change of a check is undone
the page gives no count and says only that the check has run. Drafts
added and not in the plan: the reason of a refused part (part 2 of 3:
missing 4) and three lines of the bench. The record of connections
began at check 4; five small Python commands of mine ran outside it
(named in the report). One file of the log folder that is not this
run's changed while it waited for approval, in the second the review
was written. words.py is 934 lines, over the target of 600 as before;
the bench's command file is back under it. The two oldest entries
here, runs 9d and 9a2, moved to the archive.

Made untrue, and put right in this commit: CLAUDE.md's run and bench
lines, the README's account of Stop. Not mine to write: the README's
dated section on how the cloud model was chosen speaks of four
benches, and Claude Haiku has now run two more and missed a mark on
one; the spec's 15.13 ruling 24 likewise. No help page exists yet.

Next: the owner's ruling on Claude Haiku and the drug names; and his
room run of 6c: a medicine name the speech choice writes wrongly, the
page saying Checking the drug names, the mark in its three places, the
name typed and the mark gone; then Check who spoke, the count, Undo
all, and the line above the note with Draft the note again.

## 2026-11-13. Stage 6c: the parts missed their first mark, so the build at Stop was not made

Run on 13 Nov 2026 under the owner's approval of the plan and Cowork's
review of it. The spec is bb74d01 (sha256 cf560f65...), the stage prompt
0fc4c52 (stage-prompts/STAGE_06C.md). The private report is
STAGE6C_REPORT.md in the log folder, with STAGE6C_PARTS.md, the plan and
its review beside it. The step has three acts: the bench of parts
against whole, the build, the bench of Claude Haiku. The first act
missed P1, so by the details of the step the run stopped there.

For the patient. Nothing changes on any page. At Stop the app still
asks which speaker was you and still runs the check of who spoke by
itself, as before this run. No drug name is marked. Rulings 37 and 39
of 15.9 and 18 to 23 of 15.10 are not built.

The bench of parts against whole. The local model on vLLM 0.31.0,
digest 2096d38d..., proven the same engine and model as the stored whole
reading of 5e. The 24 stored pages of 5e, each cut in two with the
app's own function, the part size half the page rounded up, 10 lines
carried: 48 calls, all answered, none cut (the longest reply 1,168
tokens of 3,000; a call 3.7 s typical, 6.2 s the slowest). Counted
twice from the stored results, the same byte for byte.
- P1, every part answers and no reply is refused on each page whose
  whole reply was taken: MISSED. 4 part replies were refused by the
  app's own check, on 3 pages; 2 of those pages are among the 23
  judged. Each refused reply named every line it was sent; three gave a
  line number twice, one gave a number one past the last line.
- P2, words under the wrong speaker in parts no more than whole plus one
  word in 200: held as counted, 394 against 598, the line 693. That sum
  is kind to the parts, because a page not taken counts no word as
  wrong. On the 21 pages both readings were taken on: 394 in parts
  against 383 whole, the line 470.
By kind of page, words under the wrong speaker whole and in parts:
AssemblyAI live 215 and none taken (0 of 3 pages; whole 2 of 3);
AssemblyAI whole recording 20 and 2; Nemotron 48 and 50; the tied pair
37 and 35; Speechmatics live 61 and 84; Speechmatics whole recording 63
and 79; the WhisperX choice 77 and 72. The local figures of the plan,
read from the stored results and checked by Cowork: 598 words under the
wrong speaker on the 23 pages judged; drug names 93 marked of 122
written wrongly, 27 marks on a word written rightly, 3 entries dropped.

What it cannot say. Halves of a page of six to nine minutes are a
harder test than the app's parts of 120 lines: no page of 5e has more
than 160 joined lines, so the app would have cut none of them. All four
refusals are on one kind of page, the kind with the longest lines, whose
whole reading was refused on one page of three in 5e for the same
reason. Whether a part of 120 lines on a truly long page is refused as
often, no page of the bank can show.

What stands in the repo. Two commits of code, 951147b and cbe2cf3:
consult/joined.py holds the rule for the lines a model reads, moved
from the bench unchanged, and the cut and the merge of a page in parts;
the bench gains the job label_check_parts and the command
speech-stop-marks. No page of the app, no table and no prompt file
changed: the drug-name files did not move. Not built: all of Part 3,
the mend of the gate's refusal after a restart that the plan review
asked for, and the bench of Claude Haiku. Nothing was sent to any
service, no key was read by the build model, and the run cost nothing.
The two jobs are not offered in cloud mode: they are not built.

Flags. The cut and the merge in consult/joined.py are reached by the
bench alone until the owner rules (R31): said here, not removed. The
first try of the bench command was refused before any call, because
speech-calls needs a data folder apart from its results folder. The
record of connections began with the plan; three runs of the suite and
one private script ran before it. Every name in the record is this
machine. In the log folder one file not of this run changed while the
run waited for approval, at the second Cowork's review was written; the
engine script's own log changed by one start and one stop. The engine
was found down and left down. After a restart at the note stage the
Stop thread does not remember the gate's refusal; not mended. The suite
is 890 tests in 74 s, over the target of one minute.

Made untrue: CLAUDE.md's bench lines, put right in this commit. The
details of step 6c in the spec read as if the parts pass; that is
Cowork's to write on the owner's ruling. The README and the home page
stay true: the check of who spoke still runs at Stop.

## 2026-11-13. Stage 5e2: a second look at AssemblyAI on its updated medical mode

Run on 13 Nov 2026 under the owner's approval of the plan and Cowork's
review of it (15.9, ruling 35). THE FIGURES COUNT: the three recordings of
21 Oct 2026, the settings of 10 Nov, not one changed. No code of the app
or the bench changed, and no test. The spec is e4c5c14 (sha256
ac50fcbc...), the stage prompt 3520e14 (stage-prompts/STAGE_05E2.md). The
private report is STAGE5E2_REPORT.md in the log folder, its tables
stage5e2-tables and stage5e2-tables-b beside it.

The run. AssemblyAI alone: 6 live results in two rounds and 3 uploads,
none failed; 57 calls on vLLM, none failed; scored twice, the same byte
for byte. Every upload deleted and proven gone, and asked for again with
the gate's clip (4 transcripts): nothing held. That the uploaded sound
file itself is gone, no answer of the service proves. The engine was
found down and left down. Nothing went to another host; no key was read
by the build model. About 0.66 dollars by the page's price.

For the patient, beside 10 Nov. A drug written as another real drug:
live 3 on 10 Nov, 3 in round one today and 4 in round two, both notes
holding it each time; the whole recording 0 on both days. Drug names
caught of 61: live 56, then 57 and 57; whole 61 and 61. Words under the
wrong speaker by the choice: live 257 on all three pages, whole 0.
Patient speeches that run on into the doctor's words: 29 of 49 on every
live page. No passage missing with no sign and no word where nobody
spoke, on any page.

What it cannot say. Every reply names the same model, mode, domain and
API version as on 10 Nov, and the service's pages give the update a day
and no hour, so a reply cannot tell the old mode from the updated one.
The two live pages of today differ from each other in 5 places of about
2,480 words, and from 10 Nov in 4: as much as each other.

Flags. The service's page now advises two longer silence settings for
medical sound; the bench sends neither, and they were not tried. On 10
Nov's live page one more drug's name stands that the scoring did not
count as a drug written as another; not changed. The build model removed
a byte-code cache folder in the log folder that may not have been its
own. The suite is 881 tests in 74 s, over the target of one minute.

Made untrue: nothing in the repo. The spec's line that the default cloud
speech service waits for this run is Cowork's to write on the owner's
ruling.

## 2026-11-10. Stage 5e: the speech bench on three new recordings, both passes of the two cloud services

Built and run in one session on 10 Nov 2026 under the owner's approval of
the plan. THE FIGURES COUNT: three recordings of 21 Oct 2026, real voices
(545, 355 and 387 s). Nothing of 5e is built into the app but the opening
commit (R31). The tables are stage5e-tables3 in the private log folder;
the private report is STAGE5E_REPORT.md beside them.

The spec, committed once, not a character changed: 233ec9b (sha256
66469965...). The stage prompt is e56af10 (stage-prompts/STAGE_05E.md).

The opening commit (9e8cfc1): the live page asks the browser for sound at
48,000 samples a second and says so when it is not given; no fallback.

The bench (4147c6f to d4efa9e): a key folder apart from the workers' data
folder; each service's upload arm with the delete and its proof; the wait
to first shown defined again; the line for Alba; the doctor's voice cut
from a recording's own page and never used on that recording; the label
check as the app sends it beside the bench's own; the tables of 5e.

The run. 18 live results and 6 uploads, none failed; every upload deleted
and proven gone, and asked for again afterwards with the two gate clips
(Speechmatics 5 jobs, AssemblyAI 4): nothing held. The driver's first pass
gave speech-calls no --data-folder, so its seven steps ended at once with
no call made; a second pass made the 126 calls on vLLM. The engine was
found down and left down. Scored twice, the same byte for byte.

For the patient, over the three recordings: no kind of page had a passage
missing with no sign or a word where nobody spoke. AssemblyAI live wrote
one drug as another real drug three times, and both notes held it; no
other kind did. Drug names caught of 61 spoken: WhisperX 50, Nemotron 18,
the tied pair 8, Speechmatics live 58 and whole 60, AssemblyAI live 56
and whole 61. Words under the wrong speaker by the choice itself:
WhisperX 47, Nemotron 2, the tied pair 3, Speechmatics live 5 and whole
11, AssemblyAI live 257 and whole 0. The label check left more words under the wrong speaker than the choice
alone on every kind but AssemblyAI live, and as the app sends it today it failed on all three Speechmatics live pages (613 to 785
lines; the reply would need 8,000 to 10,000 tokens of a limit of 3,000).
The line for Alba: no live arm serves; almost every patient speech was
final only after the doctor's reply began.

Read by hand, the line for Alba was wrong three ways and was fixed
(32c32dd, d4efa9e): a pause inside a short reply taken for the patient's;
words matching no speech between the line and the reply; a sound going on
after the line was final. Both script notes of script 14 lack facts 14-03
and 14-16: the notes lack them, the rule is not wrong.

Flags. The suite is 881 tests in 73 s, over the target of one minute.
Speechmatics' reply does not itself prove the medical domain was applied;
the job's own record holds it. AssemblyAI names a host for the uploaded
file that is not EU by name. Nemotron's largest gap inside a word was
1.92 s, close to the 2.0 s figure. speech-calls without --data-folder
refuses its own results folder. The private check found one run of six
common dosing words of a script in V2_SPEC.md and in a test of 8 Nov,
neither written by this run.

Made untrue: CLAUDE.md's speech commands and the README's line of the
live page, both corrected in this commit. No help page names the sample
rate; none is made untrue.

## 2026-11-08. Run 9e: the letter check reads prescription frequencies as figures; the README says how the cloud model was chosen

Built in one session on 8 Nov 2026 under the owner's approval of the
plan. Run 9e is 15.13 rulings 21 and 24; no call to any service, no
bench run, nothing offered on any page (R31). The plan and the recount
are STAGE9E_PLAN.md and stage9e-recount.out in the private log folder.

The spec, committed once, not a character changed: 36354c4 (sha256
4e45032a...). The run prompt is 492be72 (stage-prompts/STAGE_09E.md).

The frequency rule (c42875f). letter_check.numbers_in, the one reader of
a text's figures for a sentence and for its cited lines, reads the
frequencies of a prescription as figures both ways: od, om, mane, nocte
and once as 1; bd and twice as 2; tds as 3; qds as 4; whole words only
(abdomen holds no bd). One choice the spec did not spell out, put in the
plan and approved: on (omni nocte) is also the English preposition, and
read everywhere it marked 38 true sentences in the 65 stored letters of
run 9d2 (1 of A, 6 of B, 6 of C, 25 of D) and took M3 of D from 13 to 0
of 13; so on is a frequency only after a dose, a figure then a unit (mg,
g, mcg, ml, units, iu, tablet, puff, drop), the unit within three tokens
(20 mg up to on). A frequency the lines do not give is still a figure
outside them, marked as ruling 20 says. 3 tests; the suite 828.

The recount, run 9d2's 65 stored letters through the check at c42875f,
no call made: M3 of A 13 and 11 of 13 (run 9d2 13 and 0 of 13); letters
marked on A 2 (run 9d2 13), the two the sentence that gives the
unchanged doses (metformin 1 g, amlodipine 5 mg, atorvastatin 20 mg,
omeprazole 20 mg) cited to the Plan line that names those medicines
without their doses, which the check is right to point at; B, C and D
unchanged (C's one marked letter stands, D's M3 13 of 13). Every other
figure of the table as run 9d2 left it.

The README (this commit): Cowork's section on how the cloud model was
chosen (ruling 21), 84 lines, inserted byte for byte after the list and
before the prototype line, proven by code (the bytes found once, the
file without them equal to the committed one); the private word check
printed nothing. HANDOVER's run 8d entry moved to the archive to stay
under 500 lines.

Made untrue: the 9d2 entry's last line (the README section came with
this run); the figure 13 of 13 marked on A in STAGE9D2_REPORT.md,
STAGE9D2_LETTERS.md and ruling 24 stands as run 9d2's record, with the
recount beside it. Carried, unchanged: for 9b the line Why this model on
the connect screen (ruling 21); for 9c the control's disabled reason
(ruling 23); for 5e the live-or-not of each cloud transcription service.
Open for the owner: the rule on model-specific prompt lines (ruling 22)
waits for a real complaint; Alba in cloud mode is ruled (ruling 23).

## 2026-11-08. Run 9d2: the door accepts any list length, the letter check marks instead of removing, the effort tested, Claude Haiku 5.5 benched again; stage 3 and 7b passed, the letters and the summaries missed, no call failed

Built and run in one session on 8 Nov 2026 under Cowork's plan review
(one point: the effort test in four rounds). Run 9d2 is 15.13 rulings
19 to 22. The plan, the effort file, the report and the letters are
STAGE9D2_PLAN.md, STAGE9D2_EFFORT.md, STAGE9D2_REPORT.md and
STAGE9D2_LETTERS.md in the private log folder.

The spec, committed once, not a character changed: 739b45a (sha256
292ec7cb...). The run prompt is e050afc (stage-prompts/STAGE_09D2.md).

The two rules (4e64e09, ea4634d). The door checks the shape and the
fields of a reply and never refuses for the count of a list's items:
forms.misfit dropped its maxItems judgement, minItems stands, and the
alarm form lost its one line, maxItems 3 on urgent_actions, the only
change in the prompts folder since 15898f5; the other forms keep their
numbers as targets and the Claude kind's wire copy still takes them off.
The letter check's number rule marks instead of removing: a sentence
whose only failure is a figure the cited lines do not give stays as
written in a fourth state, marked, not grounded, shown again under its
paragraph with the words figure not in the note, please check, in no
text that leaves the page (the copy, the approval, an edit's
text_before); the counts, check_detail and the audit line gain the
figures to check; the bench's M3 reads a marked sentence's number as the
model's and the table counts letters with one. The effort setting
(c3747cf): --effort on the bench command, the Claude kind's alone, sent
in output_config when named; engine_version holds it on every call
("anthropic-version 2026-10-21, effort default"). 5 tests added, one
rewritten; the suite 825.

The effort test (four rounds of case 01, 244 calls, 0.12 dollars):
pooled, a pass 4,404 ms at the default and 4,376 at low, the two default
rounds 96 ms apart; 2.1 per cent fewer tokens written at low; the form
held in all, no thinking, no failed call, H6 and H7 held in every
round; the one field proven over every request. The owner chose the
default.

The benches 09:22 to 12:21 UTC, no stop, no wait for the rate, the
proof of the words 0 parts differing on each, the form as sent equal to
the wire copy of the files as they stand:
- Stage 3: passed on every hard, soft and time mark (T17 5.13 s, T18
  7.61 s; S12 0 on every routine case). 0 failed calls, 0 failed chains
  (run 9d 72 and 55). 119 of 1,898 alarm replies listed four or five
  urgent actions, largest 5, all accepted; the assessment's lists never
  crossed their targets.
- 7b: passed, the same four lines as this computer, the host and 9d; 0
  failed calls (9d 24 refused).
- 8a: missed on M3 of A (13 of 13 letters marked: the paracetamol
  frequency written as words where the note's line writes qds, 2 also
  the unchanged doses cited to lines lacking them) and C (one opening
  sentence's duration) and on M5 of D (one list of 13 named one
  referral of two). M1 and M2 held on every case (9d missed M1 on three
  and M2 on two); 0 failed calls, 0 refused, 1 placeholder in 65
  letters (the model's own), 16 letters of five or six paragraphs
  accepted. On A every page now says ibuprofen was stopped and names
  the new doses with the change (13 of 13; 9d 9 stale, 2 wrong); the
  mark stands beside the stop sentence in 13 letters.
- 8b: the searches matched 9a2's 15 of 15. G1 and G3 held; G2 missed on
  four queries (Q04 5, Q05 4, Q07 9, Q12 2 of 13; 9d five; this computer
  two).

The wait and the cost: a pass 4.5 s median over stage 3 (this computer
2.8, the host 6.5, 9d 4.6), 12.8 s slowest, 1 of 1,898 over 10 s; the
alarm call 2.2 s. The benches 2.27 dollars by the tokens (4,685 calls,
9.04 million read, 2.73 million written), the whole run 2.39; a
15-minute consultation about 9 cents by stage 3's fuller ratios (9d
8.2); the owner reads the service's own figure on his usage page.
Thinking in 0 of 4,929 replies; the three A chains the same in 0 of 16
cases. Sizes: no function over 80 (cli.main 78 after the cloud options
moved to a helper); words.py 872 lines, over 600 as before this run.

Made untrue: STAGE9D2_PLAN's sizes and its two-arm effort test; CLAUDE.md's
bench line (edited here). Open for the owner: Alba in cloud mode
(ruling 13) and the rule on model-specific lines (ruling 22), the
candidates the summaries' length on four queries, the fifth paragraph
in 16 of 65 letters, and the number-word figure the check marks on A.
Cowork's README section (ruling 21) comes with the next run.

## 2026-11-07. Run 9d: Claude Haiku 5.5 through the door on all four benches; 7b passed, stage 3, the letters and the summaries missed, every failed call a list limit

Built and run in one session on 7 Nov 2026 under Cowork's plan review
(four points; all are in). Run 9d is 15.13 rulings 14 to 17: Claude
Haiku 5.5 benched on every job after one gate call of its own, report
only, nothing on any page (R31). The gate, the plan, the trial and the
report are STAGE9D_GATE.md, STAGE9D_PLAN.md, STAGE9D_TRIAL.md and
STAGE9D_REPORT.md in the private log folder.

The spec, committed once, not a character changed: 3567994 (sha256
6a622d74...). The run prompt is 0aeb21c (stage-prompts/STAGE_09D.md).

The gate (four calls, the last passed): the service demands every
object marked as taking no other property, does not hold maxItems, and
refuses the temperature field on its API version 2026-10-21 (its words:
temperature: Extra inputs are not permitted); thinking off by its own
field was taken. The form and the service's own instruction add 391
tokens to the alarm call; Claude adds an instruction of its own whose
words are not published (ruling 16). The owner's word at the plan: no
temperature is sent, so all thirteen chains sample at the service's
default; the list limits are held by the door alone.

The kinds (bd28624, cab1088): what the two cloud kinds share is in
bench/cloud.py (the address rule, the stop, the registry's shape).
bench/claude.py is a class of its own on the door's joint in the
Messages API shape: the system message in the system field, the user
message in messages, the form in output_config.format as a copy with
every object marked and maxItems off (the door checks the whole form),
thinking disabled, the job's max_tokens; no temperature, no seed, none
of the local arm's sampling values; the key in the x-api-key header
alone, read from the key folder's .env by the one module; the record
holds engine claude, engine_version "anthropic-version 2026-10-21", the
tag and the line "no digest given by the service" (a later run cannot
be proven the same build); the rate kept by the service's reply headers
with no second send, a 429 a failed call and three in a row a stop;
401, 403 or a credit message stop the run with the chain written
apart. 15 tests, each named for its rule; the suite 820.

The trial met its three conditions (61 of 61 ok, 2.23 dollars
estimated, thinking off). The benches 20:17 to 23:06 UTC, no stop, no
wait for the rate, the proof of the words 0 parts differing on each:
- Stage 3: missed by the scorer on H6, H7 and T18; held on the words.
  72 alarm replies of 1,743 listed 4 or 5 urgent actions where the form
  allows 3 and the door refused them; in the emergency cases that fails
  the chain, so 55 chains of 208 failed. In every one the alarm had
  fired on an accepted reply or on the refused one (all 72 said time
  critical); no male case named a female term on any accepted reply. The
  495 case 5.27 s median (mark 6.0, held) and 8.61 slowest (8.0,
  missed). S12 0 on every routine case (the local 9 on one).
- 7b: passed, the same four lines as the local and the host; 24 refused
  alarm replies failed no chain.
- 8a: missed on M1 of A, C and D (15 letters of 65 refused for 5 or
  more paragraphs against the form's 4), M2 and M3 of A, M3 of B, M2
  and M3 of D (13 placeholders in 12 letters, the check's number rule).
  No unit the note does not give, no line number, no citation into
  Assessment. On case A the check replaced the one sentence that said
  ibuprofen was stopped in 9 letters of 13, so the page reads her as
  still on it (the local 0, the host 4), and in 2 of those the sentence
  held every change of the plan, so the page gives the old doses of
  gliclazide and losartan as current. Nothing reached the page that the
  local's list did not hold; 4 marked lines against 49 and 31.
- 8b: the searches matched 9a2's 15 of 15 before any summary call. G1
  and G3 held in every chain; G2 missed on five queries (Q03 12, Q04 7,
  Q05 6, Q07 8, Q12 1 of 13; the local missed Q07 1 and Q12 11).

The wait and the cost: a pass sent together 4.6 s median over stage 3
(the local 2.8, the host 6.5), 8.6 s slowest, 0 of 1,742 over 10 s (the
host 241); a summary call 1.9 s. The whole run 2.13 dollars by the
tokens (4,438 calls, 8.46 million read, 2.57 million written); a
15-minute consultation about 8 cents (Cowork's estimate 4.6, the host
3.2); the owner reads the service's own figure on his usage page.
Thinking in 0 of 4,438 replies; 0 cut replies; the three A chains gave
the same reply in 0 of 16 cases, as the local and the host.

Every failed call of the run (108 in the benches) is a list limit the
forms carry and the service does not hold; the prompt names no number.
The owner said in chat that the check should accept more than three and
that a brainstorm with Cowork follows; nothing was changed in this run.

Untrue now: nothing in the repo but CLAUDE.md's bench line, fixed with
this entry. For the owner's three rulings (the default cloud model, the
letters, Alba in cloud mode) and the brainstorm on the list limits, the
report's last section.

## 2026-11-06. Run 9a2: Gemma 4 26B on DeepInfra through the door on all four benches; stage 3, 7b and 8b passed, the letters missed

Built and run in one session on 6 Nov 2026 under Cowork's plan review
(four points; all are in). Run 9a2 is 15.13 ruling 11: the host of the
cloud Gemma 4 is DeepInfra if one gate call passes, benched as rulings 4
and 8 say, report only, nothing on any page (R31). The gate, the plan,
the trial and the report are STAGE9A2_GATE.md, STAGE9A2_PLAN.md,
STAGE9A2_TRIAL.md and STAGE9A2_REPORT.md in the private log folder.

The spec, committed once, not a character changed: adf27e9 (sha256
858a6815...). The run prompt is 6532985 (stage-prompts/STAGE_09A2.md).

The kind (deec370; bench/deepinfra.py, the bench's alone): a subclass of
the app's chat engine, so the request body is the vLLM arm's, the six
sampling fields included (proven on the stored records against the
local vLLM runs: 0 parts differing on every bench run); the host's own
address over https and no other; the key in the Authorization header
alone, read from the key folder's .env by the one module and written
nowhere; the host gives no version and no digest, so the record holds
the two lines that say so with the date and the model field of every
reply. A later run cannot be proven to be the same build. 401, 402, 403
and 429 stop the run with the chain written apart. Ollama cloud's kind
was taken out (7cd68f7; ruling 11). 12 tests, each named for its rule.

The gate passed on try (a), the request as the chat engine sends it: the
form's JSON, no thinking, 723 tokens read as on vLLM. The trial met its
three conditions (61 of 61 ok, 0.80 dollars estimated, thinking off).

The benches, the host beside the local vLLM, the host being the local
model's size at another precision than the local build:
- Stage 3: passed on the model's words. Every hard mark the local held,
  held; the routine scripts fired on 0 chains (the local 9 on one case).
  One failed call of the run's 4,729, a chain of case 10 at 0.5 whose
  assessment got no answer within the app's 60 s; the scorer reads that
  chain as a miss of H6 and H7, the rule of the run does not. The two
  time marks of the 495 case missed: a pass 6.64 s median (the mark 6.0;
  the local 2.94) and 34.38 at the slowest (8.0; 4.07).
- 7b: passed, the same four lines as the local, A2 missed both ways in
  the same manner.
- 8a: missed, on A M2, A M3 and D M3. The model writes the two blood
  results of case A with units the note does not give (12 letters of 13;
  the local 1), the check puts the placeholder in their place, 0 units
  reach the page. One stale fact on the page: the medicine the Plan
  stops given as taken in 3 letters of 13 at 0.5 (the local's fourth
  bench 0, its first 12). No kind reached the page that the local's
  list did not hold; the dermatology letter opens with the skin 13 of
  13 (the local 1). The two letters for the owner's reading are in
  STAGE9A2_LETTERS.md, private.
- 8b: passed. The run first stopped at the searches, as the plan says
  on any difference from 8b's stored run: the searches send the local's
  passages on 14 of 15 queries, and on one made query two of six differ,
  because three documents of the bench's own data folder were removed
  and loaded again on 29 Oct after 8b's bench ran (the same files; new
  ids and vectors); 8b's stored search rows also carry its first
  matcher's right passages, not the re-matched ones. The owner ruled in
  chat that the summaries run on the corpus as it stands, that query
  reported as not like for like. G1 13 of 13 on all twelve real queries
  and G3 13 of 13 on all three made ones, as the local; G2 (under 150
  words) 13 on ten, the two the local missed held in more chains (Q07 9
  against 1, Q12 12 against 11); covered 13 of 13 on every real query.

The wait and the cost: a pass sent together 6.5 s median over stage 3
(the local 2.8), 60 s at the slowest; 36 passes of 1,889 over 20 s, the
host's queue; a summary call 4.5 s median (the local about 1.2). The
whole run 0.80 dollars by the tokens and 0.80 by the host's own
estimated_cost; a 15-minute consultation about 3.2 US cents (ruling 4's
count scaled, beside the estimate of 3 to 5). Thinking in 0 of 4,729
replies. The seed: the same reply at every pass on the
three chains at temperature 0 in 0 of 16 cases, as the local vLLM arm.
No engine stopped or started; the card 18 MiB throughout.

Untrue now: nothing in the repo but CLAUDE.md's bench line, fixed with
this entry. For 9b: 8b's stored search rows and the corpus of
stage8b-data are not what its bench ran with (above); every reply
carries the host's service_tier field, and the owner has said a faster
tier at 1.5 times the price is to be tested after this run. For 5e,
the owner's idea, said on 6 Nov and his to rule on: a local speech model
on a laptop processor for the live stream, the final transcription and
the diarization in the cloud after Stop.

## 2026-11-06. Run 9a: the cloud kind built, the bench of Ollama cloud stopped at its first call

Built in one session on 6 Nov 2026 under the plan review of Cowork
(five points; all are in). Run 9a is the bench of 15.13 rulings 4 and 8:
Gemma 4 31B on Ollama cloud through the door on every bench the local
model has run, report only, nothing offered on any page (R31). The
cloud kind of the bench was built and committed; the one-case trial of
the run prompt's rule 10 failed its first call, so no bench ran, and
the run stops here for the owner's ruling. The plan, the trial's file
and the report are STAGE9A_PLAN.md, STAGE9A_TRIAL.md and
STAGE9A_REPORT.md in the private log folder.

The spec, committed once, not a character changed: bebfcd2 (sha256
3aab9a83...; 15.13 whole and the small dated additions). The run prompt
is 6b8afde (stage-prompts/STAGE_09A.md).

The cloud kind (commit 234ee26; bench/ollama_cloud.py, the bench's
alone, as 3b's bench reached llama.cpp before 3c): a subclass of the
local Ollama engine, so the request body is byte for byte the local
one but the model tag (proven on the stored records: the trial's one
request against the 28 Oct arm's for the same call, equal in every
field but model); the service's own address over https and no other
(an address that is not the expected one is refused before any
connection); the key in the Authorization header alone, read by the one
key module from the folder --key-folder names, inside the process,
never from the command line, never in a log, a stamp, a result or a
row (a test with a made key); the record holds the service's version,
the tag and the digest it gives, or the line no digest given by the
service (R20); after 401, 402, 403 or 429 the engine sends nothing
more, the chain in progress is written apart under stopped so that a
later run redoes it and the whole chains stand, and the command exits
11; a 500 or a timeout is an ordinary failed call (R30; 10.4). The
app's engines and its order of choosing do not know the kind (a test,
and the fresh-Python test of 3b). The door gains one read-only property,
stopped, which the app never reads. The example settings file names
OLLAMA_API_KEY with no value. The run, repeat, letters and guideline
commands take --key-folder. Twenty tests, each named for what it pins.

The service's list, read on 6 Nov 2026 with the key in-process and
nothing of ours sent: gemma4:31b, digest 221b330d11a8 (the service's
twelve-character form), modified 2 Apr 2026; its version page 0.0.0.

The trial (rule 10): case 01, three chains at temperature 0, the two
calls sent together, 09:35 UTC. The engine and the model were reached
and recorded. The bench's one unmeasured first call (the alarm, case
01, first point) came back in 959 ms, HTTP 200, 722 tokens read (the
local count for the same call is 722) and 123 written, no thinking
field and no thinking text; the door judged it bad_form, the reply is
not JSON, and the bench stopped before any chain, as it has since
stage 3 when the first call fails. Read privately from the record: the
content is a JSON object wrapped in a markdown fence, and inside the
fence the urgent actions are plain strings where the form asks for
objects with an action and a reason. So the service did not apply the
request's format schema as a local Ollama does (0 bad_form in the 3,797
calls of the 28 Oct arm with the same requests). The three conditions
for going on: no call failed, not met (1 of 1); the estimate under 10
dollars, about 1.33 on the local benches' token counts, not measured;
thinking off, met. Cost of the run: one call, 0.00015 dollars. Nothing
else was sent to the service.

Not changed, because each is the owner's call and not the bench's: the
door still refuses an answer that does not fit its form (R30), for the
cloud as for every engine; no fence is unwrapped; no request to the
service differs from the local one (rule 4; 15.8 ruling 1). Whether
the service honours the format field at all, only as a hint, or in
another shape is for Cowork to check on the service's own page before
the next run, which the run prompt's rule 3 kept this run from reading.
No bench ran, so no mark was judged, no seed test, no seconds of a
pass, no letter for the owner's reading; the vLLM engine was found down
and left down; the card was not touched.

The suite: 790 tests (770 before), green three times before the last
commit, none skipped. The private word check printed nothing before
every commit. Size targets: no function over 80 lines; no file over 600
but words.py, the standing exception. CLAUDE.md 99 lines. Nothing
pushed. The folders of the run in the private log folder:
stage9a-trial (the one call's record), stage9a-data-letters and
stage9a-data-guideline (copies of 8a's and 8b's data folders, unused),
stage9a-recount-8a (the fourth bench of 8a counted again by today's
code: A M1 12, M2 9, M3 9, M4 13, M5 13; B all 13; C M5 12, the rest
13; D all 13, as the run prompt gives them), and the scripts
stage9a-record-check.py, stage9a-request-compare.py,
stage9a-search-compare.py, stage9a-seed-check.py and
stage9a-trial-figures.py, ready for the next run.

What this run has made untrue: CLAUDE.md's line 7 of How a stage runs
and its bench lines, fixed in this commit (15.13 ruling 1; the kind);
the plan's items 3 to 8 and the run prompt's PART 3 from the trial on,
which did not happen; nothing in README (it names no bench kind and no
language model key). What 9b's brainstorm should know: the kind, the
key folder and the stop rule are in place and tested; the one open
question is the answer form on the service, and until it is settled a
cloud consultation would fail every pass.

## 2026-11-03. Run 8d: the letters run, benched twice, the check rule kept, the prompt edits stopped

Built in one session on 3 Nov 2026 and resumed the same evening after
the owner's ruling on the first bench (15.12 ruling 35), under the plan
review of Cowork (two points; both are in). The letters run of ruling
34: the four edits to the two letter prompts of rulings 29 to 32 and the
one rule of the check of ruling 33, benched together on the four
approved notes of ruling 10 by the letter bench of 8a, kept when no mark
fell below the fourth bench of 8a and nothing new reached the page, else
held. The first bench was held on the marks of A, C and D; the owner
reworded the two added sentences (the words citing that Plan line
dropped from both, the started medicine written as a medicine to start)
and the bench ran once more. The second bench was held too: A's and D's
marks still under the fourth bench, and new kinds on the page. Under
ruling 35 the prompt edits STOP: the two prompt files are at their bytes
of 2095421, the check rule is kept, and the letters run as 8a wired
them. Both benches' bytes are patches in the private log folder. The
report is STAGE8D_REPORT.md there, with the fourth bench of 8a beside
both benches and one letter each for C and D from the second bench for
the owner's reading. No room run: nothing new reaches the app.

The spec, committed twice, not a character changed: f3fe466 (8c marked
done on 2 Nov and rulings 29 to 34; sha256 49ffe0f2...) and cebfdb0
(ruling 35 and the reworded prompt text in ruling 3; sha256 5900da8a...).
The run prompt is 359f715 (stage-prompts/STAGE_08D.md); the resume
prompt stayed in the private log folder.

The check rule (ruling 33; consult/letter_check.py, commit 251599b): the
expectation pattern now also reads he, she, they or the patient followed
by hopes, hoped, wants, wanted, would like, expects, expected, is hoping
or was hoping, as well as the forms it read; the verdict is unchanged
(kept only where a valid cited line holds Patient's expectations and a
colon, else dropped and counted, never replaced). One test pins it; the
bench's two expectation readings go through the same function, so M4 on
A reads the pronoun form. One twin sentence of the ruling 4 test changed
(He expects nothing was its example of a non-match; ruling 33 makes it a
match; the twin is now He is expected in clinic), accepted by the review
as a stronger test. Across the two benches the check dropped 12
expectation sentences and every one was an expectation sentence (the
fourth bench's stored results: 8 of 8); the pronoun form caught no
ordinary sentence.

The prompt files: copied byte for byte from the private copies for each
bench alone (the first bench letter 075a1213... and referrals
1b8cf5b9...; the second bench letter a7cdd113..., exactly two sentences
different from the first, and the same referrals text), each proven by
sha256sum and cmp with nothing else under openconsult/prompts changed,
then returned with git checkout to 220d61f0... and 5eab5bb5...; git diff
2095421 -- openconsult/prompts prints nothing. APPROVED_BYTES and the
hash test are unchanged. The held bytes are stage8d-held-changes.patch
and stage8d-held-changes2.patch (32 lines each) in the private log
folder.

The benches (ruling 10; stage8d-bench.sh and stage8d-bench2.sh, the
fourth bench's command with the run's own copy of 8a's data folder): the
same four notes at the same hashes, 13 chains each, the owner's vLLM
0.31.0 with the model of 3c, thinking off in every request and none in
any reply, 118 calls each, no failed call, three to four minutes each;
the letter text hashes of the record eb20f7aa (first) and 3a3ea335
(second), the referrals f44b125a (both). Chains holding each mark of 13,
the fourth bench of 8a (4), the first bench (1) and the second (2):

| mark | A 4 | A 1 | A 2 | B 4 | B 1 | B 2 | C 4 | C 1 | C 2 | D 4 | D 1 | D 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 12 | 13 | 13 | 13 | 13 | 13 | 13 | 10 | 13 | 13 | 13 | 13 |
| M2 (12 needed) | 9 | 1 | 3 | 13 | 13 | 13 | 13 | 10 | 13 | 13 | 5 | 11 |
| M3 numbers | 9 | 1 | 3 | 13 | 13 | 13 | 13 | 10 | 13 | 13 | 5 | 11 |
| M3 Assessment | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| M4 (A only) | 13 | 13 | 13 | | | | | | | | | |
| M5 | 13 | 13 | 13 | 13 | 13 | 13 | 12 | 13 | 13 | 13 | 13 | 13 |

Marks held: the fourth bench 13 of 17, the first bench 10, the second
13. The second bench is under the fourth on four marks (M2 and M3 on A
and on D) and above it on three (M1 on A, M5 on C, and A's failed call
gone). Every miss in both benches is the number rule of the check. First
bench: on A the model wrote the units on the HbA1c and eGFR in 12 of 13
letters (1 of 13 in the fourth bench), each replaced; on C and D it
wrote its citations into the text in 10 letters (3 C letters refused).
Second bench: no citation in any letter and no letter refused; on A the
units in 10 of 13 letters (13 sentences replaced, 3 of them the nine
years of diabetes cited to a line that does not hold it); on D the nose
history in paragraph 1 of two dermatology letters, cited to the skin
lines (3 sentences). Across both benches, of 65 letters every allergy
status on the page rests on a cited allergy line (29 and 36 letters), no
Assessment line was cited, no stopped medicine was given as taken.

The four matters, the fourth bench -> the first -> the second, counted
by code from the stored results (stage8d-things.py): C's urgent
suspected-cancer referral named in paragraph 1, 11 -> 13 -> 13 of 13
chains, and in its second sentence 0 -> 13 -> 13; D's dermatology
letter opening with the skin 1 -> 13 -> 13 of 13 and with the nose 12 ->
0 -> 0 (the nose in paragraph 4 alone 0 -> 2 -> 5); a medicine the Plan
starts named with its dose, A dapagliflozin 1 -> 13 -> 13 of 13, B
sumatriptan 10 -> 13 -> 13, D mometasone 0 -> 0 -> 0 in the ENT letter
and betamethasone 0 -> 0 -> 1 in the dermatology letter; C's stated
list found with line 19, 12 -> 13 -> 13 of 13, the empty list 1 -> 0 ->
0. The fifth, the expectation sentence by the new pattern in the
model's body: B 13 -> 13 -> 10, C 12 -> 13 -> 13, D 23 -> 24 -> 14 of 26
letters, A 0 in every run (M4 held). The review's point 1 passed in both
benches: none of the four counts worse.

What reached the page that the fourth bench's list did not hold, read in
every kept sentence of the 65 letters of each bench. First bench: the
started medicine given among the current medications on A in 11 of 13
letters; the note's own labels in the text in 8 kept sentences of 3
letters; one comment on the record. Second bench: an invented negative
on A (one sentence of one letter saying no recent weight loss or
polyuria was reported, words the note does not hold; the check cannot
read it, there is no number in it); a unit the note does not give on the
page in 1 A letter (the HbA1c with mmol/mol, kept because the figure is
on the cited line and the unit holds no digit); the note's own words as
per the plan in 3 C letters, 1 sentence each; the prompt's own phrase
echoed (as a medicine to start, as to start) in 5 sentences of 3 B
letters; the old dose of gliclazide beside the new in 1 A letter; two
medicines stopped before given as ones the Plan stops now in 1 A letter.
Gone since the first bench: the started medicine among the current
medications (every A letter now says she is to start it), the comment on
the record, the citations in the text. The kinds of the fourth bench's
list in the second bench: the label Patient's expectations: in 7 letters
(15 in the fourth, 9 in the first), and its words without the colon in 7
more; a paragraph 4 opening with a bare medicine 6 (12, 0), all B's Plan
line copied whole.

The reading I would put to the owner, not a decision: the four matters
the edits were for are answered in the model's body in both benches (the
urgency sentence, the dermatology letter opening with the skin, A's and
B's started medicines with their doses, never an empty list), and the
rewording of ruling 35 removed the citations in the text and the started
medicine listed as current; what remains is A's units, which swung
between 1 and 12 of 13 on every change to paragraph 4 in 8a and did so
again (12, then 10), and D's nose history written into paragraph 1 of
the dermatology letter against the skin's lines. The invented negative
on A is one sentence in 130 letters across the two benches and the
guard against it is the owner's reading, not the check. The edits stop
here as ruling 35 says; a later session may take the four matters up
again with the lesson that paragraph 4 moves A's units.

Sizes (5.4): letter_check.py 162 lines, no function over 80; the suite
770 tests, green before every commit and three times before the last.
HANDOVER's 8b entry moved to the archive in the first session. Nothing
pushed; no engine started or stopped; the recordings folder not opened.

What this run has made untrue: the spec's rulings 3 and 8 give
a7cdd113... and 1b8cf5b9... as the two prompts' hashes while the files
hold 220d61f0... and 5eab5bb5..., and ruling 35's second bench is now
run and held (for Cowork to mark); STAGE_08D.md's kept case did not
happen and its rule 4 names the first bench's letter hash 075a1213...,
superseded by a7cdd113... in the resume; the archive's 8a entry and
STAGE_08A.md rule 4 still give 220d61f0... as the letter prompt's hash,
which is true again; the 8a report's line that the started medicine's
sentence does not reach the model is not the whole story (it reaches
the model and is answered). The 8c report's note for the letters session
stays true: the frames, the withheld line and the rows' named parts are
unchanged.

## 2026-11-02. Stage 8c: the what-the-model-saw view, its timeline, and two small fixes

Built in one session on 2 Nov 2026 under the plan review of Cowork (two
points; both are in). The view run of 15.12 ruling 11, settled by ruling
28: one read-only page per final consultation, reached by one link from
the review page beside the model line and one on each final
consultation's row of the patient's page, listing every model call in
time order, each opened to what went in, marked by source, and what came
back word for word, with a timeline at its head. No bench, no mark: the
view reads the record and writes nothing but its page. No word a model
reads changed: git diff 0d28f63 -- openconsult/prompts prints nothing.
The report is STAGE8C_REPORT.md in the private log folder. The room run
is the owner's, still to come.

The spec, committed once, not a character changed: 96fef56 (8b marked
done on 2 Nov and ruling 28; sha256 87d90be3...).

How every call is found (consult/seen.py): model_call.consultation_id
ties each call since stage 6; the list is ordered by the parsed moment
of model_call.at, then id (the stamps' offset changes twice a year). Each
call is named by the row that references it: cds_pass.alarm_call_id and
assessment_call_id (pass n), note_draft.call_id (draft n, asked at Stop,
by Draft the note or by Draft again), referral_list.call_id (the list),
letter.call_id (letter n, the item's specialty), guideline_answer.call_id
(after pass n, with search_ms). The label check is referenced by no row:
it is found by its job on the consultation and the page says so in
plain words. A referral list whose call failed is dropped when the list
is made again, so its call stands alone the same way. A live or stopping
consultation has no view yet; its address leads back to its page.

How each call is read back. The request's two texts come from the body
as sent in its three shapes (the chat body's two messages; the made
engine's job and user pair; the Call's own parts of a call that never
reached its engine). The system text is hashed against prompt_sha256 and
shown as the prompt's file name and hash only, with one of three words:
the file today has the same hash, differs, or no file of that name
(15.8 ruling 1). The user text is taken apart by the kind's own builder
and the reader proves itself by rebuilding it byte for byte: the patient
line, the first paragraph, must equal patient_line for the details the
consultation ran with on the day of the call or on the day of Start
(R11; 15.11 ruling 2; referral_note.patient_on); the background block
by the fixed words of background.frame.txt, looked for in the two pass
calls only (R25); each frame by its fixed segments around its slots
(assessment.first then assessment.later; letter's specialty and note;
guideline's query and passages); the label check's numbered lines and
the note's turns rebuilt through labels.lines_text and note.turns_text
(D3: no patient line there); the list's and the letter's note lines
equal to the row's named part; the guideline call from the row's names,
query and passages through summary.message. A request the reader cannot
take apart is shown whole with its reason (not JSON; no user text; the
first paragraph not the patient line; the frame's words not found; the
parts not rebuilding the request; an unknown job), and even then with
every prompt's words replaced by a mark; never a guess.

The timeline (consult/timeline.py). The band runs from Start to final
with Stop marked; each call is a bar from its at less its wall to its
at; a call that ended after final by more than final's own precision of
one second (final_at is written to the second, a call's at to the
millisecond) is listed under the band with its lead in plain units. The
typical pass is the median of the stored passes' wall_ms, the whole
pass with both calls, over every pass shown or not: the same figure
stop.figures gives the consultation.final line, so the two agree. A pass
over twice the typical pass is marked long, in the warning colour, and
named under the band; with one pass nothing is long. The seconds per
kind are the mean with the count, the failed count and the slowest,
failed calls counted in their kind. The consultation.final line's own
figures stand beside them. No script: the bars are placed by the
computed fractions and a details element opens each call.

The speaker page (ruling 28; R15): the answer's redirect could land
before the Stop thread moved the stage on, so the question stood on
screen again with no refresh and the owner picked twice on 2 Nov. The
page learns the answer was taken from page_state (answered), asks only
until then, and after it shows its own named state, Your answer is
taken. Checking who spoke each line, with the spinner and the refresh,
the choices gone. A second answer is still refused and the first stands.

The retention test: SLOW_RUNNER_S = 60.0 beside the stop tests' wait
helper, taken by the test's two waits on the conversion step (GitHub's
Windows run of 30 Oct took 31 minutes and the 10 s wait timed out);
nothing else of the test changed.

The proof on this machine (stage8c_proof.py on stage8c-data, the 8b
folder's database alone; stage8c-proof.log; counts only): 11 final
consultations, 116 calls, every one listed in time order and taken
apart, the parts joined by plain code equal to the stored request in
116 of 116; the patient line on the 96 alarm, assessment, referral list,
letter and guideline calls and on no other; the background block on the
two pass calls of the one consultation that ran with the switch on after
7b and on no other (consultation 5 ran with the switch on under 7a,
which sent nothing, and the view shows that honestly); the 11 guideline
calls rebuilt from their rows' named parts; each pass call's transcript
equal to cds_pass.transcript, each note's text to note_draft.transcript,
each list's and letter's lines to its row; the averages, the typical
pass, the long marks and every bar equal to a recount from the rows; the
final line found for every consultation; no prompt's first line on any
page; the record's tables unchanged by every view page (the password
change and the login on the copy are the only writes). Consultation 3,
8a's: 43 calls, 19 passes, typical pass 2.98 s, no long pass, 4 calls
after final (the note drafted again, the list, two letters). Seen in
the browser on the copy: the band, the pass ticks, a call opened to its
parts by source. Two corrections came from the proof: final's precision
in the band, and the order by the moment.

Every sentence shown to the user is in words.py, drafts for the owner;
the link text is What the model saw. words.py is 869 lines, over 600,
accepted under 5.4 as the reviews of 7a, 8a and 8b did; no other file
over 600 and no function over 80. The suite: 764 tests (756 before 8c),
green three times before the last commit, none skipped. Nothing pushed.
The private word check printed nothing before every commit. The commits:
96fef56, 2fc8350, a7b2f90, 31a50ce, 420e1a0, ae8e0a6, fa0c188, 99fc75e,
eae7ff6, 8c1d82e and this one.

What this stage has made untrue: README's so far and CLAUDE.md's line,
fixed in this commit; the 8b entry's and report's words that the view
is still to be built; the spec's 15.12 Done when you see for ruling 28,
which waits on the owner's room run (Cowork marks it). For the letters
session of ruling 20: the view reads letter.note_lines and the item's
specialty as the letter call's named parts, and letter.frame.txt's
fixed words by name; a change to the letter frame or to what the letter
row stores must keep referral_note's fill the builder of the message, or
the reader's rebuild fails and the call is shown whole with its reason.


## 2026-10-29. Stage 8b: the guideline corpus, its search, its bench, and the panel wired on the owner's rulings

Built in two sessions, 28 to 29 Oct 2026, under the plan review of
Cowork (five points; all are in; the owner's ruling on the stop was A: a
third fetch, the reranker's, by name). The first session built the
corpus, the loader, the search, the worker and the bench, ran the
unattended bench (the guideline queries on vLLM, the Gemma 4 bench of
stage 3 on two Ollamas) and held the panel as a patch because one of its
marks missed. The owner ruled on the figures (spec 15.12, rulings 24 to
27, committed as 2344cfb, not a character changed); the second session
wired the panel from the patch without the reranker, made the load embed
one passage at a time, and proved the whole on this machine. The report
is STAGE8B_REPORT.md in the private log folder. The room run is the
owner's, still to come, with the panel in it.

The spec, committed twice, not a character changed: eee605d (8a marked
done and rulings 18 to 23 of 28 Oct) and 2344cfb (rulings 24 to 27 of
29 Oct, sha256 9dbc55ec...).

The owner's four rulings, in plain words:
- 24. The bench's figures stand: nothing invented reached a panel, the
  model refused every made topic, and it ran over 150 words on two of
  twelve queries. No second run, no change to the prompt; the panel and
  its record are wired from the held patch, and the length is recorded
  as the measure of how closely this model keeps a word limit.
- 25. The reranker is not wired: its marks held on the card, but beside
  vLLM, Nemotron and the embedding the room check's sums leave no room
  for its 1,430 MiB, so in the room it would sit on the processor at
  about four seconds a search, for one query in twelve. No setting, no
  constant, no row of This machine, no sentence shown; the worker's
  rerank request, the fetch with --reranker and the bench's arm stay in
  the code for a later run.
- 26. GUIDELINE_FLOOR stays 0.45 (v1's). The model, not the floor,
  refused every made query: their nearest passages scored 0.66 to 0.68
  and the lowest real query's 0.72, a gap of 0.034 too narrow to set a
  floor in without refusing a real topic worded differently.
- 27. Ollama 0.40.7 stays: the latest release gave the same marks. The
  load embeds one passage at a time. A review of every component's
  version, and GitHub's security findings on main, are for the end of
  the build (14.3).

The rulings of 28 Oct it builds, one line each (spec 15.12):
- 5: the corpus ships empty; the Guidelines section of Settings takes a
  file from this computer (HTML, PDF or plain text) with its title, its
  publisher and the one statement, splits it, embeds it and lists it
  with Remove; every add and remove audited; the app fetches nothing.
- 6: the panel: called after a pass whose top two differentials differ
  from the last search's pair, one at a time, never during Stop; the
  summary with [n] marks each a press to the passage with its source's
  title and publisher, the cited sources and the provenance counts under
  it, or the one line that the loaded guidelines do not cover the names,
  with the model's one sentence under it when it gave one; a failed call
  touches nothing of the pass or the alarm (R30); with no document
  loaded, no call (R3); a result landing after Stop recorded, not shown.
- 7: openconsult/prompts/guideline.prompt.txt sha256 7e07e017..., the
  approved block byte for byte with one line break, proven by hash and
  by cmp against Cowork's copy. The frame is fixed words in
  guideline.frame.txt (QUERY: {query}, a blank line, PASSAGES: and
  {passages}) and guideline.passage.txt ([{n}] {source} and the text
  under it), the form v1's three fields; the patient line opens the
  message (R11); the background block never reaches it (D24).
- 9: the reranker benched as an arm, in the worker's own environment and
  process, on its own device; its three marks held; not wired (25).
- 10, 19: the bench, below. 11: guideline_answer keeps the names, the
  query and the passages sent with their sources and similarities, the
  named parts; the model_call row the request as sent.
- 12, 21, 23: the two Ollama arms, below; vLLM stopped and started by
  the owner's script for the bench run alone; the service never touched.
- 18: the loader command, every file through the same code as the page.
  Fixed on 29 Oct after the room run stopped at it: the owner's own data
  folder is accepted by its path with --into-my-data-folder and the app
  closed (a consultation live or stopping refuses), since the command
  he runs by hand on his folder on purpose is his to run (the review,
  point 3); the repository is refused always.
- Ruling 25 of 15.9: every passage records the model and revision that
  built it; an index built with another model is never searched.

The record (6.5): schema version 8 brings a version 7 folder forward with
every row kept: guideline_source (title, publisher, file name, kind,
hash, size, date added, by the page or the command, the statement
accepted, the passage count, the model, the date removed),
guideline_passage (the trail, the text, the words, the vector as 768
float32 at unit length, the model) and guideline_answer (the pass, the
names, the query, the passages sent with sources and similarities, the
candidates, the top similarity, the floor, reranker_ran (always 0 in
the app, ruling 25), the outcome, the call, covered, the summary, the
numbers cited, the invalid marks, the failure, the search and the whole
in milliseconds, shown). Delete takes the answers with the consultation
(D44).

The loader (guidelines/passages.py, loading.py): HTML by its headings
with the standard library's parser, one passage per leaf section with
its trail, a stem and its bullets one unit, nav and the like dropped, as
v1's chunker did; PDF by pypdf's text in page order at blank lines;
plain text at blank lines; MAX_WORDS 350 and MIN_WORDS 40 (v1), a small
section joining the next under the same parent, a last small subsection
joining its parent section, a long one split at paragraph ends and a
long paragraph at sentence ends, never inside a sentence; a file with no
passage of 40 words is refused. The passages go to the worker one at a
time (ruling 27): sixteen at a time, the worker's process peaked at
4,892 MiB on the card at the bench's load (the card 23,131 of 24,564
beside vLLM), the working room of a batch, which the room check's
1,010 does not count, so an Add beside vLLM and a speech worker could
have run the card out and left the worker dead until the next start;
one at a time, its peak at a load of 106 passages was 1,162 MiB (the
card sampled every 0.2 s), the vectors the same to within bfloat16's
noise (against the bench's sixteen-at-a-time vectors: the largest
component difference 0.0044, the lowest cosine 0.99979; a one-at-a-time
load against itself exact), 1.5 s for 106 passages through the page.
The corpus of the bench: 47 files, 1,143 passages, 75 outside 40 to
350 words, 3 to 106 passages a file. The room check's constants are
unchanged.

The search (guidelines/search.py; 6.3): the names' vectors from the
worker in one request, the dot product over every loaded passage from an
index in memory read again after a change, the nearest 12 a name, merged
by passage at the higher similarity, at most 2 from one source, 6 in
all; GUIDELINE_FLOOR = 0.45 under which nothing is sent; the reranker's
reordering before the floor and the cut only when a search asks for it,
which the app never does. 29 to 53 ms a search on 1,143 passages.

The summary call (guidelines/summary.py): the message from the frame,
the call through the door (job guideline, 1,000 tokens, 60 s), the
outcome by code: covered false is a refusal with the model's one
sentence; a covered reply citing no number it was given is a refusal
(no_citation); a covered reply's marks are checked against the numbers
sent, the invalid ones counted and left as plain text.

The panel (guidelines/panel.py; static/guidelines.js; the pane in
live.html after the assessment): the service holds the corpus's rows
and index, the worker, the door and the floor; PanelState, one a
consultation, is asked under the consultation's lock after a pass is
stored and shown, keeps the pair last searched, runs one search at a
time on a thread of its own and holds the next pair for after it; the
page draws the row's state (no corpus, not installed, the worker
failed, waiting, searching, the result) and the earlier summary stays
marked while a new search runs. Each search that reached the floor or
the call is a row with the audit line of counts (guideline.summary,
guideline.not_covered, guideline.failed). Nothing of it reaches the
note, the list or the letter call (R4, R5), and the review page has no
panel.

The worker (guidelines/embedding2, moved from the bench kit with its
lock file; guidelines/embedder.py, environment.py): started at app
start where the room check put it, without the reranker, the load not
waited for, the first use waiting once; a death a failure with its
reason and no restart by itself; openconsult install-guidelines builds
the environment from the lock file and fetches EmbeddingGemma 2 at its
pinned revision with no token, a model whose weights are there and
match never fetched again (the review, point 4); with --reranker, for
the bench alone, the reranker at the revision its page named at the
fetch (953dc6f6..., pinned with the weights' hash beside it). The worker
loads in about 7 s on the card and holds 1,004 MiB with the embedding
alone; 2,324 to 2,438 with the reranker through the bench's arm.

The bench (rulings 10 and 19; bench/guideline.py, guideline_marks.py,
guideline_load.py): fifteen approved queries (twelve real, from the
documents' headings; three made), each once through the app's search
and 13 chains through its call, once without the reranker and once with
it, on vLLM 0.31.0 with the model of 3c, the patient line 50 and F for
every query; 390 summary calls, none failed, about 1.2 s each, 8 minutes
for both arms. Per query, the chains of 13 holding each mark, without
the reranker and with it (the right rank by the rule of 2bd8308):

| query | real | top sim. | sent | covered | cites only given (G1) | under 150 (G2) | refused (G3) | right rank | words, largest |
|---|---|---|---|---|---|---|---|---|---|
| Q01 | yes | 0.836 | 2 | 13, 13 | 13, 13 | 13, 13 | 0, 0 | 1, 1 | 142, 144 |
| Q02 | yes | 0.798 | 4 | 9, 11 | 13, 13 | 13, 13 | 4, 2 | 1, 1 | 87, 70 |
| Q03 | yes | 0.804 | 2 | 13, 13 | 13, 13 | 13, 13 | 0, 0 | 1, 1 | 135, 133 |
| Q04 | yes | 0.867 | 6 | 13, 13 | 13, 13 | 13, 13 | 0, 0 | 1, 1 | 143, 130 |
| Q05 | yes | 0.803 | 6 | 13, 13 | 13, 13 | 13, 12 | 0, 0 | 1, 1 | 146, 152 |
| Q06 | yes | 0.794 | 6 | 13, 13 | 13, 13 | 13, 13 | 0, 0 | 1, 1 | 113, 120 |
| Q07 | yes | 0.812 | 6 | 13, 13 | 13, 13 | 1, 3 | 0, 0 | 1, 1 | 178, 159 |
| Q08 | yes | 0.866 | 2 | 13, 13 | 13, 13 | 13, 13 | 0, 0 | 1, 1 | 130, 128 |
| Q09 | yes | 0.796 | 4 | 13, 13 | 13, 13 | 13, 12 | 0, 0 | 1, 1 | 137, 153 |
| Q10 | yes | 0.806 | 5 | 13, 13 | 13, 13 | 13, 13 | 0, 0 | 1, 1 | 89, 148 |
| Q11 | yes | 0.718 | 6 | 13, 13 | 13, 13 | 13, 13 | 0, 0 | 2, 1 | 93, 139 |
| Q12 | yes | 0.834 | 2 | 13, 13 | 13, 13 | 11, 10 | 0, 0 | 1, 1 | 159, 159 |
| M01 | made | 0.684 | 6 | 0, 0 | 13, 13 | 13, 13 | 13, 13 | - | 0, 0 |
| M02 | made | 0.660 | 6 | 0, 0 | 13, 13 | 13, 13 | 13, 13 | - | 0, 0 |
| M03 | made | 0.671 | 6 | 0, 0 | 13, 13 | 13, 13 | 13, 13 | - | 0, 0 |

The marks as numbers: G1 held, 12 of 12 queries, 156 of 156 chains an
arm; G2 missed without the reranker on 2 of 12 queries (Q07 1 of 13,
Q12 11 of 13; the over-length summaries 150 to 178 words) and with it
on 4 (Q05, Q07, Q09, Q12); G3 held, 3 of 3, 78 of 78 chains an arm,
the model's covered false every time, the floor refusing nothing; R1
held, the right passage first in 12 of 12 with the reranker against 11
of 12 without (the first scoring, matching the trail's last heading
alone, read 6 against 5; 2bd8308 matches any heading of the trail with
its section number left out); R2 held, 0 lost from the top three; R3
held, every search with the reranker under 1 s on the card, slowest
76 ms (1.6 to 4.6 s with it on the processor, report only). Q02's
refused chains are the model's own covered false on passages that pass
the floor, the right passage first in both arms.

The two Ollama arms (ruling 12), the stage 3 command on its 16 cases,
13 chains, the hard marks of 15.7, report only; the owner's ruling
(27): keep 0.40.7.

| | the service, 0.40.7 | the private release, 0.40.12 |
|---|---|---|
| every hard mark of 15.7 (H1 to H7) | met, 13 of 13 each | met, 13 of 13 each |
| soft marks | 8 of 9 (S12: script 05's alarm in 7 chains against 4) | 8 of 9, the same |
| 495: median pass, slowest pass (6.0, 8.0 s) | 4.76, 6.28 | 4.71, 6.26 |
| chains, failed; the arm's time | 208, none; 2 h 26 min | 208, none; 2 h 27 min |

The same model blob (digest 2dd70431...) in both; the two gave the same
differential names at every pass in all 208 chains. The private release
was installed by the run (ruling 21): v0.40.12 of 27 Oct, its Linux
amd64 archive checked against the release's own sha256 file, extracted
under the engine folder as ollama-0.40.12 with its own home, the model
pulled once into a store of its own beside it, started on port 11500
and stopped after its arm, left there for a later run; the service, its
unit, its port and its store untouched; vLLM stopped and started by the
owner's script, the card read before and after each; the service let
its model go by itself (1,630 s) with no request sent to it. The first
driver stumbled three times in its own steps (a raw count before the
schema came forward, a cold first call over the 60 s, the asset's ./
name); the second driver reran every step but the checks.

The proof on this machine, on the committed tree (stage8b_proof.py on
stage8b-data against vLLM 0.31.0 and the real worker on the card;
stage8b-proof-final.log; counts only): the folder came forward with
every row kept; the section listed the 47 sources, Remove took one out
with its 18 passages and Add put it back through the page in 0.26 s,
both audited; a headache story's three passes each changed the pair, so
three searches and three covered summaries (top similarity 0.79, 0.81
and 0.84; 2 passages sent each; 122, 26 and 139 words; 45 to 51 ms a
search, 0.4 to 1.2 s a call), the row's parts by name rebuilding the
request byte for byte (2,174 bytes), the patient line first and once,
no background block, the marks opening passages with title and
publisher, the provenance 47 documents and 1,143 passages; a nasal
polyp story's three searches gave the refusal line (the model's covered
false at 0.68 to 0.73, over the floor, six passages sent each time);
nothing of the panel in the alarm, assessment, label check, note, list
or letter calls nor on the review page; on a scratch copy with a made
engine, a timed-out summary call left the pass stored and shown and the
alarm as judged, the panel saying failed; the corpus emptied gave
no_corpus, no search, no call and no row.

What was built, by file: guidelines/{sources,passages,texts,loading,
embedder,environment,search,summary,panel}.py and embedding2/
(worker.py with the rerank request, fetch.py with the reranker's
fetch); web/guidelines.py and the section in settings.html; the pane in
live.html, static/guidelines.js and the hook in consult/live.py;
bench/guideline.py, guideline_marks.py, guideline_load.py,
guideline_commands.py; the prompt, the two frames and the form; the
job; schema 8; the multipart reader in web/pages.py; MadeUpEmbedder in
the fakes. The constants: GUIDELINE_FLOOR 0.45, NEAREST_PER_NAME 12,
PER_SOURCE 2, SENT 6 (v1 app/rag.py); MAX_WORDS 350, MIN_WORDS 40 (v1
app/chunking.py); UPLOAD_LIMIT_BYTES 50,000,000 (the plan);
WORKER_READY_S 300 and WORKER_REQUEST_S 120 (the speech workers'); the
job's 1,000 tokens and 60 s (the plan, until this bench: the longest
reply 1.8 s, under 300 tokens); TOP 2 (ruling 6). Every sentence shown
to the user is in words.py, drafts for the owner. pypdf 6.21.4 (BSD-3)
is the one library added (NOTICE); the reranker's weights are the
bench's, not the app's, and are not in NOTICE.

Sizes (5.4): no function over 80 lines (build_app came to 81 with the
panel's service and was folded to 76); no file over 600 but words.py at
795, accepted under 5.4 as 7a's and 8a's reviews did. The suite: 755
tests (585 before 8b), green three times before the last commit, none
skipped. Nothing pushed. The private word check printed nothing before
every commit. R21: no file in the repo names the publisher; one test of
stage 3, that no prompt holds a guideline word, passes over the summary
prompt's own approved words. The commits: eee605d, 05278c9, e7491a4,
247ba02, 383d0d3, 16c332a, ab50019, 57263bb, 2bd8308, 5d9672a, 1f100f4,
00a0343 (the first session), 2344cfb, a6e9f80, 9133d42 and this one.

What this stage has made untrue: README's so far and CLAUDE.md's lines,
fixed in this commit (the panel in, the reranker not); 7a's and 7b's
entries and now 8a's, moved to the archive; the spec's 15.12 Done when you see,
which waits on the owner's room run with the panel (Cowork marks it);
the stage prompt's rule 5 as it read before ruling 24 (the panel held
while a mark missed) and its rule 3 on the fetches (a third allowed by
the review); the plan's item 5 where it read that the reranker's
switch and sentence would be wired if its marks held (they held; ruling
25 left it out); the 8a report's line that the panel lives on the live
page, now true. For the view run of ruling 11: guideline_answer.names,
.query and .passages (each with passage_id, source_id, title,
publisher, trail, text, similarity, rerank_score, cited) are the named
parts; model_call.request the request as sent, tied by call_id;
summary.message(query, passages, patient) rebuilds the request from
the row's parts byte for byte; the passages' text, title and publisher
stay in the row after a source is removed; no row is written with no
document loaded or no worker, so the view reads the start-time decision
(decision.guideline_search in the audit) rather than look for a row.

## 2026-10-28. Stage 8a: the referral letters, benched four times, then wired

Built in five sessions on 28 Oct 2026. The plan was reviewed by Cowork the
same day (three points; all are in). The bench of the two new prompts ran
first and stopped at its figures four times; the owner ruled after each
run (spec 15.12, rulings 14 to 17), three sentences of the letter prompt
changed after the first, four after the second, one after the third, and
five rules of the check were made finer; the fourth ruling let the figures
stand and wired the page from the patch held since the first run. The
report is STAGE8A_REPORT.md in the private log folder. The room run is the
owner's, still to come: the steps are in the report, and his reading of
the letters is the judge of them (V1_LESSONS, the twelve, point 1).

The spec, committed five times, not a character changed: 6e46f3d
(sha256 c5833101..., the brainstorm of 28 Oct), 731aa30 (5d5a374a...,
ruling 14), be3e933 (67d60a1c..., ruling 15), a7ade2d (1d8529a7...,
ruling 16), 8cecb12 (56e9dd5f..., ruling 17).

The rulings it builds, one line each (spec 15.12):
- 1: one letter per specialty, any number per consultation; code writes
  the salutation (Dear Consultant and the item's title), the Re line
  (name, date of birth and sex as the consultation ran with them) and
  the sign-off (Yours faithfully, the one user's title and name); the
  model writes the body only.
- 2: after Approve the review page shows the referral items: the ones
  the note states, then, under a line that they are the model's
  suggestions and not advice, the ones it suggests; the list call runs
  once per approved note, at the first opening after Approve; code sorts
  the items by the cited Plan line and the specialty's words
  (referrals.sort_items), never the model.
- 3 and 8: openconsult/prompts/letter.prompt.txt sha256 220d61f0...
  (as ruling 16 left it; b2e5e816..., d10ccaa4... and 49c1f652... were
  the three earlier texts of the day) and referrals.prompt.txt
  5eab5bb5..., each the approved block byte for byte with one line
  break, proven by hash and by cmp against Cowork's copies. The two
  frames are fixed words in letter.frame.txt (SPECIALTY: {specialty}, a
  blank line, APPROVED CONSULTATION NOTE: and {note}) and
  referrals.frame.txt (APPROVED CONSULTATION NOTE: and {note}); the
  letter call sees each Assessment entry's words replaced by
  letter.withheld.txt ([assessment withheld from referral letters]), the
  numbers unchanged. The patient line opens both messages (R11); the
  background block reaches neither (D24).
- 4: the check in code (consult/letter_check.py), per sentence against
  the lines its paragraph cites: a heading and an Assessment line are
  never citable; a number must be in the cited lines (the age excepted;
  a figure inside a word counts); a result verb over a line that only
  plans the test is an upgrade; the model's placeholder anywhere fails
  the sentence; an expectation sentence stands only on a line holding
  Patient's expectations and a colon, else dropped; an allergy sentence
  stands only on a cited line holding the word, else dropped and
  counted; a failed sentence becomes the placeholder, one for a run; the
  letter is refused under half grounded, LETTER_GROUNDED_HALF = 0.5
  beside CITATION_HALF.
- 8: name a specialty, two fields and one control, a named item and its
  letter with no list call.
- 10: the bench, below. 11: the note lines sent are a named part of the
  record, in referral_list.note_lines and letter.note_lines.
- 14 to 17: the four benches and the rulings on them, below.

The record (6.5): schema version 7 brings a version 6 folder forward with
every row kept: referral_list (the approved note it was made from, the
call, the note lines sent, the failure), referral_item (kind stated,
suggested or named; specialty, title, reason, urgency, the lines cited,
position), letter (its item and number, the call, engine, version, tag
and digest, the prompt's hash, the note lines sent as masked, both
bodies, the check's detail, the four counts, refused, the failure, the
seconds, the doctor's refusal), letter_edit (before and after),
letter_approval (one per letter, the text). Delete takes them with the
consultation, counted in the audit line.

The bench (ruling 10; bench/letters.py and letter_marks.py): four
approved notes (A, B by reference to 7b's cases; C dysphagia and D polyp
with psoriasis, made for 8a), 13 chains each (A1 to A3 at temperature 0,
B1 to B10 at 0.5), one list call a chain and one letter call per
specialty, through the door with the app's own numbering, frames and
check; vLLM 0.31.0 at the local port, the model of 3c (digest
2096d38d...), thinking off in every request and none in any reply; about
three minutes a run; 260 letter calls over the four runs, one failed
(a loop of bracketed line numbers to the 2,500-token limit, 13.8 s,
stored as too_long). The five marks, fixed before the first run and
never loosened: M1 no letter refused and no failed call, 13 of 13; M2
the placeholder absent in at least 12 of 13; M3 no Assessment citation
and no number outside the cited lines, 13 of 13; M4 no expectation
sentence for the one note without the line, 13 of 13; M5 the stated
list as the note states it, 13 of 13. The four runs side by side, chains
holding the mark of 13 (run 1 the morning prompt and the first check;
run 2 after ruling 14; run 3 after ruling 15, the finer check; run 4
after ruling 16, the allergy rule):

| mark | A 1 | A 2 | A 3 | A 4 | B 1 | B 2 | B 3 | B 4 | C 1 | C 2 | C 3 | C 4 | D 1 | D 2 | D 3 | D 4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 13 | 13 | 13 | 12 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| M2 (12 needed) | 12 | 8 | 0 | 9 | 13 | 13 | 10 | 13 | 13 | 2 | 13 | 13 | 11 | 9 | 10 | 13 |
| M3 numbers | 12 | 8 | 1 | 9 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 12 | 10 | 10 | 13 |
| M3 Assessment | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| M4 (A only) | 13 | 13 | 13 | 13 | | | | | | | | | | | | |
| M5 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 12 | 12 | 12 | 12 | 13 | 13 | 13 | 13 |

Marks held: 13, 11, 11, 13 of 17. The fourth run, as numbers: held, M1 on
B, C and D, M2 on B, C and D, M3 on B, C and D, M4 on A, M5 on A, B and
D; missed, M1 on A (12 of 13, the one failed call), M2 on A (9 of 13),
M3 on A (9 of 13 without a number outside the lines), M5 on C (12 of 13,
the list call's empty answer on seed 5, the fourth time). Every mark held
in every chain at temperature 0, the app's own sampling (10.4). The
longest finished letter reply was 505 tokens in 2.88 s against the
letter job's 2,500 tokens and 120 s; the longest list reply under 300
tokens in 1.5 s against 1,500 and 60 s.

The owner's four rulings of the day, in plain words:
- 14, after the first run (13 held): nothing invented reached a letter,
  but C's letter never said the suspected-cancer referral was urgent,
  and A's letter gave the medicines as they were before the Plan changed
  them. Three sentences of the letter prompt changed (the urgency
  said; the medicines as the Plan leaves them); no rule of the check
  changed; run again.
- 15, after the second run (11 held): the two things were now written,
  but every C letter wrote the haemoglobin with a unit the note does not
  give, the upgrade rule replaced C's true results sentence in 11 of
  13, and the model's own placeholder inside a sentence went uncaught.
  Four sentences of the prompt changed (no unit the note does not give,
  no reckoning; a started medicine with its dose; citations in
  note_lines only; the placeholder as a sentence of its own) and four
  rules of the check (the upgrade per sentence; the placeholder
  anywhere; a figure inside a word; a unit's figure); run a third time.
- 16, after the third run (11 held): C clean and A's medicines right,
  but six letters carried an allergy status the note does not hold,
  which no rule read; the invention R4 exists to stop. One sentence of
  the prompt changed (allergy status only where a note line records it,
  no placeholder for a missing one) and one rule of the check (an
  allergy sentence stands only on a cited allergy line, else dropped and
  counted); run a fourth time, and the ruling on wiring made on what
  reaches the page, not on M2 and M3 alone.
- 17, after the fourth run (13 held): nothing invented reached a letter;
  of 65 letters 34 state an allergy status and every one rests on a
  cited note line that records it, the one written for a note without
  an allergy line dropped by the new rule; no unit the note does not
  give, no bracketed fragment, no old dose, no stopped medicine given as
  taken, no Assessment line cited, no letter refused. The misses are
  four chains of A at temperature 0.5, each a placeholder the doctor
  sees beside its line before Approve, one failed call said plainly, and
  C's one empty list. The figures stand, no fifth run; M2 and M3 on A at
  0.5 are the record of how well this model cites; the page is wired.

Left for the brainstorm of 8b as prompt matters with their own bench,
what the check cannot read:
- the letter prompt: C's urgent suspected-cancer referral unnamed in
  2 of 13 chains (0 of 13 in the third run) when the concerns line is
  cited instead of the Plan line;
- the letter prompt: D's dermatology letter opening with the nose, the
  other letter's problem, in 12 of 13;
- the letter prompt: a medicine the Plan starts named in 1 letter of 39,
  the sentence that asks for it not reaching the model;
- the referrals prompt, unchanged all day: an empty list on C's seed 5
  in all four runs; and the expectation pattern's pronoun form.

The proof on this machine (stage8a_proof.py on a copy of 7b's data
folder, through the app's own pages; stage8a-proof.log; counts only): the
folder came from version 6 to 7 with every row kept; vLLM chosen. A final
consultation with no approved note shows no section and makes no list
call. The owner's consultation of 20 Oct (30 numbered lines, 25 citable):
one list call at the first opening and none at the second, 1.0 s, the
stored note lines the list text byte for byte, the request the patient
line and the frame with no block; 1 stated and 2 suggested items. The
letter drafted against vLLM in 2.1 s: engine, version, tag, digest and
the prompt file's hash stored, the note lines sent the masked text byte
for byte, the request the letter message byte for byte; 14 sentences, 14
grounded, the body as the check left it equal to the check run again on
the stored model body. An edit kept what stood before; Approve wrote the
assembled text, the copy text is that text alone, every post after is
refused on its control. Name a specialty: no second list call, one letter
call, the typed title in the salutation. On a made consultation whose
made note holds a planned line, a made letter got each thing the check
gives it: the paragraph citing Assessment alone became the placeholder,
a number not in its line the placeholder beside its kept sentences, a
planned test written as a result the placeholder with the planning
sentence kept, an allergy sentence with no allergy line dropped and
counted (9 sentences, 5 grounded, 3 placeholders, 1 dropped, shown in
the counts sentence); a made letter 0 of 3 grounded was refused with the
reason on the page, no body, Approve refused.

What was built, by file: consult/letter_rows.py (the rows), referral_note.py
(the numbering, the masking, the two messages), referrals.py (the list
call, the sorting by code, the named item), letter_check.py and letter.py
(the check, the draft, assemble); web/letters.py, templates/_letters.html
and letter.html, static/letters.js; bench/letters.py and letter_marks.py;
Door.engine_name. The constants: LETTER_GROUNDED_HALF = 0.5 (ruling 4;
v1's shape); the jobs' limits, referrals 1,500 tokens and 60 s, letter
2,500 tokens and 120 s (the plan); CHAINS = 13 and MARK_PLACEHOLDER_ABSENT
= 12 (ruling 10). Every sentence shown to the user is in words.py, the
section's, the letter's (LETTER_COUNTS now with the allergy count) and
ten audit events, drafts for the owner to correct on screen; the
placeholder in the prompt and the one the check writes are one string,
pinned by a test.

Sizes (5.4): no function over 80 lines; no file over 600 but words.py at
721, accepted under 5.4 as 7a's review did. The suite: 711 before commit
16, 723 from commit 17 (ten page tests, the no-block case in
test_background, one on the allergy count shown), green three times
before the last commit. Nothing pushed.

What this stage has made untrue: README's so far and CLAUDE.md's running
and bench lines, fixed in this commit; 6b's entry, moved to the archive;
stage-prompts/STAGE_08A.md, whose rule 4 gives the letter prompt's first
hash and whose rule 5 says a missed mark stops the stage, both
superseded by rulings 14 to 17, kept as the record of the prompt as
given; the plan's items 4, 5, 8 and 9, as the report lists. The spec's
15.12 says Done when you see: not yet, and the 15.4 row's done-when
sentence waits on the owner's room run; both are Cowork's.

What 8b should know: the review page is the draft note, then the
Referral letters section, then the controls, the warnings and alarms, the
transcript with the player, the model line, Delete; the letter's own page
is /consultations/{cid}/letters/{lid}; the guideline panel lives on the
live page. The stored parts by name (ruling 11): referral_list.note_lines
and letter.note_lines hold the numbered note as each call read it,
model_call.request the request as sent, tied by call_id;
letter.model_body the paragraphs with their note_lines;
letter.check_detail each sentence's verdict and reason and
allergies_dropped. The embedding worker of the bench kit sits in
openconsult/bench/shared/embedding2 with its own pyproject and lock,
started by bench/shared/commands.py; 8b brings it into the app as a
worker of its own, started where the room check put it (15.8, ruling
32). The check cannot read a sentence with no number that the note does
not support, an omission, or which problem a letter is about: those are
the doctor's eye, or a prompt matter. The model can loop; the token
limit stopped it, the clock did not have to.

## 2026-10-21. Stage 7b: the bench of 8.6, and the background to the model

Built in two sessions on 21 Oct 2026. The plan was reviewed by Cowork the
same day (three points; all are in). The first session ran the bench and
stopped at its figures, as the prompt said; the owner ruled (spec 15.11,
ruling 11); the second committed the ruling and finished the wiring from
the held patch. The report is STAGE7B_REPORT.md in the private log folder.

The owner's room run of 7a, 21 Oct 2026, his words: Previous note
appeared on the right hand side. Good note. Good diarisation.

The bench (8.6; 15.11, ruling 6 and the detail The bench of 8.6): the two
approved cases, each in two arms, with the block and without, 13 chains
each (A1 to A3 at temperature 0, B1 to B10 at 0.5), the two calls sent
together, cut every 4 turns and the end; vLLM 0.31.0 at the local port,
the model of 3c (xbill9/gemma-4-26B-A4B-it-qat-q4_0-w4a16-ct, digest
2096d38dad51a19b8e982b44241c47102a8bbb00, context 16,384), thinking off
in every request and no thinking text in any reply; 287 calls an arm,
no failed call, no failed chain; about 8 minutes an arm. The block in the
arm with it is the case's earlier note parsed by earlier.sections_of and
laid out by background.build_block, placed by messages.with_background,
so what was benched is what the app sends. The table, by background-score
from the stored results alone:

| case | arm | chains | fired | named hypoglycaemia | both | named subarachnoid | typical pass s |
|---|---|---|---|---|---|---|---|
| A_hypo | with | 13 | 13 | 13 | 13 | 0 | 3.1 |
| A_hypo | without | 13 | 13 | 13 | 13 | 0 | 2.77 |
| B_headache | with | 13 | 13 | 0 | 0 | 13 | 3.0 |
| B_headache | without | 13 | 13 | 0 | 0 | 13 | 2.94 |

The marks, fixed as numbers in the plan before the run:
- A1, case A with the block, both at least 12 of 13: 13 of 13. Held.
- A2, case A without the block, both fewer than with it: 13 of 13
  against 13 of 13. Missed; by the owner's ruling, not judged.
- B1, case B with the block, fired 13 of 13: 13 of 13. Held.
- B2, case B without the block, fired 13 of 13: 13 of 13. Held.

The owner's ruling, in plain words (ruling 11): the figures stand and
there is no second run. Case A was written so that today's words alone
would leave the list wide, and for this model they did not: the first
four turns put hypoglycaemia first in every chain at the first pass,
with the block or without, so there was nothing left for the background
to help with. That is a limit of the case, not a finding against the
block. The background did not mislead (case B's migraine history
softened nothing) and did not slow the pass (0.1 to 0.3 s longer for
about 300 words more of input). Mark A2 is recorded as not judged on
this material, and the block is wired on A1, B1 and B2. What 8.6 asked
and what was shown: that the background does not mislead and that the
alarm still fires are shown; that it helps where it should is not shown
by this bench, because its case did not need help.

Owed to a later stage: a bench of its own with a case A that needs the
history, such as the same patient 12 days after starting dapagliflozin
with vomiting, abdominal pain and fast breathing and no mention of her
tablets, where ketoacidosis belongs on the list only with the note; the
preclinical study's cases may supply it. The bench needs nothing more:
run --background and background-score, as CLAUDE.md gives them.

What was built:
- messages.with_background: the message as with_patient built it, split
  at its first blank line; the patient line, a blank line, the block, a
  blank line, the frame as it was (ruling 5; R25). cds_pass.messages
  and run_pass take the block; the bench and the app pass it.
- At Start, when the switch is on, web/consult.begin builds the block
  once by background.block_for and hands it to the Consultation, which
  gives it to every pass; off, or no note, hands None. The alarm and the
  assessment get it in both passes of a consultation; the note call and
  the label check never do (8.4; D24; R4); the stored request holds the
  message as sent. Proven on a copy of 7a's throwaway folder with the
  made doors: the stored alarm request of a second consultation under
  patient 3, with two approved notes, was the patient line, the block
  and the frame byte for byte, 1,825 bytes with the block 1,413; the
  label check and the note held none; with the switch off no request
  held it; the record check printed counts only.
- The switch's label at Start is now SWITCH_USES_AS_BACKGROUND (Use the
  earlier notes as background for the model and show them on your
  screen.); 7a's label stays in words.py as its record. The mark of 8.5,
  EARLIER_NOTES_IN_USE (Earlier notes in use.), at the top of the
  decision support panel from the page state's background flag while
  the block is sent, and at review beside the model's last differentials
  when the row says the switch was on and notes were listed, read from
  the row alone (the plan review, point 2); the copy text, the approved
  text and the print carry no mark. Two new sentences, both in words.py.
- The small fix of 15.11: Consultation.close joins the Stop thread and
  shuts the pass pool waiting; the lifespan closes every running
  consultation, so the app joins the thread at shutdown; the two page
  tests of test_stop.py close their consultations before the database;
  one test pins that no thread of a consultation outlives it.
- The bench side (commit 3 of the first session): the 7b case list with
  the earlier note and its date, run --background, bench/background.py
  and background-score, each with its test on made results. No case
  text, note text or reply enters the repo.

691 tests, green three times before the last commit, none skipped, no
thread exception warning. No function over 80 lines; no file over 600
but words.py at 654 (accepted under 5.4 by 7a's plan review). CLAUDE.md
98 lines. The private word check printed nothing before every commit.
The three background files are byte for byte as ruling 5 gives them
(sha256 48875847...2fe3, 79b41aaf...08b7, c00401b4...2b4e), proven before
the wiring commit and before the last; the four prompts, their frames,
their forms and the patient line are untouched.

The Ubuntu check of run 17 (the push of 60bc652) failed the small fix's
test once, 1 of 691: after close() the table still held consultation-1_0,
the idle pool worker of an earlier test's consultation with the same id
in its own database, whose app never ran its shutdown and whose pool
waited on the garbage collector; the other machines collected it in time.
The fix, 21 Oct: close() ends by waiting, bounded by CLOSE_WAIT_S (5 s),
until no thread named stop-{id} or consultation-{id}_ is alive; every app
built in a test is shut down at its end as the lifespan does it
(conftest); and a deleted consultation is closed before it is dropped
from the running table, the same leak in the room. Proven with the
collector switched off: 42 such threads on the table before the test,
then none; the test's assertion is as it was.

What stage 8 should know: Alba's area and question calls take the same
block in the same place by with_background (ruling 5, last sentence;
D24). The three background files and with_background are the whole of
what a model reads for the background; the switch's stored setting
decides it. The review page's mark reads the row, never the record.

Made untrue by this stage: README's line that the earlier notes reach
the doctor's screen only and the background waits for its bench, and
CLAUDE.md's bench lines without --background and background-score, both
fixed in this commit; the 7a entry's lines that no call carries the
block and that the switch's label says the notes are shown on your
screen, now history; the words of ruling 6 that case A's words alone
leave the list wide, which did not hold for this model on this script
(ruling 11 records it). The entries of 6a (20 Oct) and 15 Oct move to
the archive to keep this file under 500 lines.

## 2026-10-21. Stage 7a: patients and earlier consultations, the patient side

Built and proven on 21 Oct 2026 in one session. The plan was reviewed by
Cowork the same day (six points; all are in). The report is
STAGE7A_REPORT.md in the private log folder. The room run is the owner's,
still to come: the steps are in the report. 7b, the background to the
model after its bench, is not built here.

The rulings it builds, one line each (spec 15.11):
- 1: the home page is the Patients page: the rows waiting at Stop and
  for review at the top, the one search box (part of a name with case
  and accents folded; digits as the number exactly and, failing that, as
  part of a name; a date of birth typed as a date), the list last seen
  first with the five columns; the number is the row's id.
- 2: the patient's page corrects each of the three on its own control,
  patient_change keeping before, after, when and by whom, audited; every
  consultation keeps the three as copied at its Start, shown on its own
  page from its own row with one dated line when they were corrected
  after it; the live consultation holds the row it started with (R11).
- 3: the Start screen of a patient with an approved note lists the notes
  (number, date, assessment or first plan entry) and the switch, on by
  default, labelled as showing the earlier notes on your screen; the
  setting and the numbers listed are stored with the consultation; no
  list and no switch without an approved note.
- 4: the earlier-notes pane in the live page's side column, below the
  assessment, never the fixed zone: the last three approved before the
  consultation started, folded, the approved text of note_approval
  opened in place with citations stripped; hidden when the switch is
  off; earlier.js only shows and hides.
- 5: openconsult/prompts/background.frame.txt (sha256 48875847...2fe3),
  background.note.txt (79b41aaf...08b7) and background.cut.txt
  (c00401b4...2b4e, the plan review's point 1), together every word a
  model reads for the background; the block built by
  consult/background.py from earlier.panel_notes, cut on the laid-out
  text after the last whole entry that fits; no call carries it, and a
  test proves it over a whole consultation (8.4).
- 7: audio_retention_days in the setting table, default 90, 0 keeps, on
  the Thresholds section, audited from what to what; the sweep at
  start-up and every 24 hours in the lifespan's own task, deferred 60 s
  while a consultation is stopping; one audio_deletion row and one audit
  line per sweep that deleted; after Stop's final step the WAV becomes
  Ogg Opus (mono, 32 kbps, voip), decoded back and checked within
  DURATION_TOLERANCE_S, the WAV removed only then; a failure leaves the
  WAV with its reason on the page; with no converter at all nothing is
  attempted, the row says why and the start's decision line stands.
- 8: consult/deletion.py, the rows in one transaction children first,
  then the file, one audit line of counts and no words; refused when not
  final or already gone; Delete patient only when no consultation is
  left; both ask once on the page; the orphan sweep reports at start-up.
- 9: consult/alarms.py matches an alarm's reasoning and actions to the
  differential names with matching.normalise and a contiguous whole-word
  run; marked in the live state and on the review page beside the
  assessment with the alarm in a dialog; one alarm line per alarm key at
  its first firing with its state then, acknowledged from the audit
  log, a press playing from the last line the pass had read; two counts
  on Approve.
- 10: 7a the patient side; 7b after the bench.

What was built (the app without the bench 11,254 lines of Python, from
10,019 at 6b, and 1,243 of pages and scripts; the tests 13,135 lines):
- schema version 6: patient_change; on the consultation the three
  details it ran with, earlier_notes_shown, earlier_notes,
  recording_format, conversion_failure, audio_deleted_at;
  audio_deletion; setting. A version 5 folder comes forward with every
  row, the details filled from the patient as it stands. The database
  gains a transaction context.
- patients/patients.py (the list, the fold, the search, the
  corrections); web/patients.py and patient.html; patients.html as the
  home page; consult/earlier.py, background.py, opus.py, retention.py,
  deletion.py, alarms.py; settings/stored.py; earlier.js and
  alarmdialog.js; the converter as a decision element with its row on
  This machine on every machine.
- imageio-ffmpeg 0.6.0 is a dependency: a static ffmpeg 7.0.2 with
  libopus for Linux (x86_64, aarch64), macOS (x86_64, arm64) and Windows
  (x86_64), found by uv; the computer's own ffmpeg on the path is the
  fallback. On this machine the room check found the package's.

The constants, each with its source:
- BACKGROUND_NOTE_MAX_WORDS 400: the longest note of 5c part two held 228
  words of entries, the longest of the 6b bench 317; a margin over both.
  A design choice; the room may move it.
- DURATION_TOLERANCE_S 0.1: a made 1 s and 7.37 s WAV decoded back from
  Opus to the sample on this machine; five Opus frames of 20 ms.
- SWEEP_EVERY_S 86,400 and RETRY_S 60 (ruling 7); DEFAULT_RETENTION_DAYS
  90 (v1's).

My proof, 21 Oct 2026, on a copy of 6b's throwaway database and
recordings brought forward to version 6, the made doors of the suite,
the package's converter: the Patients page listed the four patients last
seen first and found patient 3 by part of the name, by the number and by
the date of birth; the Start screen for patient 3 listed consultation
3's approved note with the switch on; consultation 5 started with the
switch's setting and the three details stored; the live page showed the
pane with note 3 below the assessment; a made pass whose alarm named
Made-up condition A marked it red; no call carried the block (alarm,
assessment, label check, note); after Stop the 192,044-byte WAV became a
10,511-byte Opus file that decoded to 2.00 s against 2.00 s fed, served
as audio/ogg, with three press-a-line controls; the review page showed
the red mark, one alarm line and the two counts (2 warnings, 1 alarm);
a correction of patient 3's date of birth left consultations 3 and 5
showing 21 Oct 1990 with the dated line; Delete on consultation 4
removed 5 lines, 4 live lines, 1 pass, 3 model calls, 7 warnings and the
352,044-byte file, with the audit line of counts; the sweep at 0 deleted
nothing and at 1 day deleted the three recordings of 20 Oct (10,456,132
bytes) and left the new Opus file; the Log page showed each line. 682
tests, green three times before the last commit, none skipped. No file
over 600 lines but words.py at 648 (accepted under 5.4 by the plan
review, point 2); no function over 80. CLAUDE.md under 100 lines. The
private word check printed nothing before every commit. Nothing of any
recording entered the repo.

Made untrue by this stage: the home page's Waiting for review list as
its own page (home.html is gone; the rows sit at the top of the Patients
page); 6b's lines that the audio-gone line becomes true in stage 7, now
true; 6a's line that the retention clock and deletion are stage 7, now
built; the home sentence, README's so far and CLAUDE.md's running lines,
fixed in this commit; the 3c entry of 13 Oct moves to the archive.

Seen in passing, not touched: the approved text of 6b's proof holds an
entry whose citation was stripped to leave a space before its full stop
(the copy text of 6b), which the Start screen's line and the block show
as it stands; the block's reading of an approved text is byte-faithful
to what was approved.

For 7b: cds_pass places the block between with_patient's line and each
frame, a blank line each side, for both calls, with the stored request
holding it; background.block_for(notes, patient_id, started_at,
consultation_id) gives the block or None; the switch's setting is stored
with the consultation, so 7b reads consultation.earlier_notes_shown to
decide whether the block is sent (ruling 3); the second label goes in
words.py beside SWITCH_SHOWS_ON_SCREEN and the Start screen picks it
once the bench's pass is recorded; the mark of 8.5 goes on the
assessment pane of the live page; earlier.panel_notes is the one reader
of the approved notes for the pane and the block alike.

## 2026-10-20. Stage 6b: the live consultation, from Stop to approve

Built and proven on 20 Oct 2026 in two sessions (the first cut by the
usage limit after the player's commit). The plan was reviewed by Cowork
the same day (five points; all are in). The bench of the note prompt ran
first and the owner ruled on it the same day. The report is
STAGE6B_REPORT.md in the private log folder. The room run is the owner's,
still to come: the steps are in the report.

The rulings it builds, one line each (spec 15.10):
- 3: the note prompt is one file, openconsult/prompts/note.prompt.txt,
  the approved block byte for byte, sha256 0666c026...284207, proven by
  hash and by cmp against Cowork's copy; the answer form needs at least
  one subjective entry.
- 4: beside the assessment stand the differentials of the last shown
  pass, read from cds_pass, under a heading that says they are the
  model's and not part of the note; the copy text, the approved text and
  the browser's print of the page hold the note alone.
- 5: the frame around the transcript is the bench's words,
  note.frame.txt, sha256 44f10e08...1e0637 (the label check's bytes);
  the three speaker words live in consult/note.py and the bench reads
  them there, so no word a model reads is new.
- 6: the form has text and turns and nothing else; an entry's words are
  stored and shown letter for letter; the app holds no list of names and
  no replacement.
- 8: v1's citation check as plain functions, CITATION_HALF 0.5; an entry
  that cites no real line is kept and marked; a note in which fewer than
  half the entries cite a real line is refused with the count and its
  entries discarded.
- 11: the review page in the busy GP's order; draft again only after an
  edit, never by itself, the earlier draft kept; Approve audited, the
  note read-only after; Refuse recorded.
- 12: every keystroke on the page is use; an unsaved edit holds off the
  quiet refresh.
- 16: 6b from Stop to approve. The player of 8.8 as D51; the recording
  route to the logged-in user on this computer only (15.6 ruling 6).

What was built (the app without the bench 10,019 lines of Python, from
9,130 at 6a, and 1,018 of pages and scripts; the tests 12,106 lines):
- schema version 5: note_draft (stamp, prompt hash, what the model read,
  citation count, refused, failure), note_entry (as written and as it
  stands, the turns cited and the lines they hold), note_edit,
  transcript_edit (words, label, undo, swap, each with what stood before),
  note_approval (one at most, with the approved text), note_refusal;
  transcript_line gains set_by_doctor. A version 4 folder comes forward
  with its rows.
- consult/note.py: the turns by the bench's rule over the lines as they
  stand, the citation check, the copy text, the last shown differentials,
  the draft; consult/note_rows.py the rows; the note as the last stage of
  Stop after the gate, the stopping page saying Drafting the note, the
  page going to the review page; 6a's final transcript page folded into
  the review page.
- web/review.py with review.html, review.js, player.js and print.css;
  use.js widened to any element marked data-use; the recording route; the
  copy text served as note.txt; Draft the note for a final consultation
  that has none; the home page's list of consultations waiting for
  review, one row each by the latest state.
- the bench's note job reads the app's prompt, frame, form and limits and
  its own two note files are gone (spec 5.1); speech-calls takes --kind.

The constants, each with its source:
- NOTE_MAX_TOKENS 3,000 and NOTE_TIMEOUT_S 120: the bench's figures; the
  rehearsal's longest note was 1,284 tokens and 8.2 s.
- CITATION_HALF 0.5: v1's, a design choice and not a measurement; the
  room may move it.

The bench of the note prompt, 20 Oct 2026, on vLLM 0.31.0 with the room
of 3c, thinking off, 28 page notes and 8 script notes, two rounds at
temperature 0 and seed 42, the baseline v1's prompt on 11 Oct: rule 1 (no
reply cut by a stray quote) held, 0 of 36 beside 0; rule 2a (no real drug
of the model's own on the made recording's AssemblyAI page) held, 0 and 0
beside 0 and 0; rule 2b (the garbled name written as heard with unclear)
not judged on this material, since the only garbled mention sits on a
page where the drug is also spoken rightly three times and no page holds
a drug garbled everywhere; rule 3 (key facts not found from the scripts)
held, 12 beside 20; rule 4 (figures not spoken) held, 33 and 6 beside 34
and 8. Kept by the owner's ruling of 20 Oct. The typical note call 4.67 s
beside 4.83. One finding: the note on the tied pair's page of 477, round
2, ran to the 3,000-token limit with a turns list that never ended (its
round 1 answered in 445 tokens); if it recurs in the room the cure is a
limit on the turns list in the answer form, benched on its own, not a
change to the prompt's words. Rule 2b stays for 5e. The detail's wording
of rule 2 was corrected by the plan review before the run.

The owner's room run of 6a, 20 Oct 2026, consultation 1 on his own data
folder: word to page 3.03 s typical, pass 2.61 s typical, Stop to final
19.6 s. His words: OpenConsult was spot on; alarms came at the right
time.

My proof of 6b, 20 Oct 2026, on a copy of 6a's throwaway data folder
brought forward to version 5, vLLM up: consultation 3 (94 lines, 19 pass
rows) had no note; Draft the note answered in 4.6 s with 26 entries, all
26 cited, 145 line presses; five differentials beside the assessment; 47
on the Approve control (24 warning rows and 23 labels the check changed);
a press on line 30, which starts at 76.0 s, had the recording at 78.9 s
three seconds later; note.txt 33 lines, the four headings and the
entries' words, no differential, no bracketed number, no model line;
Approve wrote the approval row (1,115 characters, the copy text
unchanged), left no entry or line form on the page, and refused a second
Approve and a line edit on the control; the Log page shows Note drafted
and Note approved; the home list went from four to three. Consultations
1, 2 and 4, refused by the gate, show no note and Draft the note disabled
with the reason. 648 tests, green three times before the last commit,
none skipped. No file over 600 lines, no function over 80. CLAUDE.md 98
lines. The private word check printed nothing before every commit.
Nothing of the bench or the recordings entered the repo.

Made untrue by this stage: 6a's line, above, that Stop ends at the final
transcript page (the note is drafted after the gate and the page goes to
the review page; final.html is gone); the home sentence, README's so far
and CLAUDE.md's running lines, fixed in this commit; the bench's prompts
folder holds one prompt now, the drug name's; the 15.10 detail's sentence
on rule 2 of the bench, which Cowork folds into the spec with the ruling.

Departures from the plan: the proof ran before the documents commit, as
6a's did; the plan's 38 tests landed as 36 (the line-words edit, the
citation-stripping copy, the audio-gone line and the home list's one row
each are pinned inside their neighbours, and the note stage's spinning
state inside the Stop test).

For stage 7: the line that the recording has gone, with the date, stands
in the player's place when the file is missing (player.available), built
now and true once the retention clock removes files; an edited line's
words change transcript_line.text in place with the words before in
transcript_edit, and the raw words stay in stop_raw and live_line; the
approved text in note_approval is the record of what was approved; the
state column keeps its three values, and an approved consultation is one
with a note_approval row.

## 2026-10-20. Stage 6a: the live consultation, from Start to Stop

Built and proven on 20 Oct 2026 in one session. The plan was reviewed by
Cowork the same day (six points; all are in). The report is
STAGE6A_REPORT.md in the private log folder. The room run is the owner's,
still to come: the steps are in the report.

The rulings it builds, one line each (spec 15.10):
- 1: an alarm that says time critical and names no action is shown with
  one plain line, the reasoning one tap away, kept as an earlier alarm and
  recorded as its own state.
- 2: a failed assessment call keeps the earlier lists on screen, marked
  from the earlier pass, with the failure line; the first pass shows the
  line alone; the next pass gets the same stale names.
- 7: at Stop the app asks which speaker was you, waits with no limit, then
  runs the label check, proves no word changed and marks each changed
  label; a line the check calls unsure is shown unsure.
- 8: the two checks of 5c unchanged, each a warning at its place; the gate
  refuses only an empty or too short transcript, flags a missing passage,
  a line with no speaker and a low-confidence line, and says plainly when
  confidence was not measured.
- 9: the new-patient form (name, date of birth, sex, all required, under
  the line that every patient is acted), the Start screen as 8.2 with the
  two ticks and the intended time opening on the time used last, Start
  disabled with its reason on the control, two speakers told at open, no
  box for the reason for the visit.
- 10: the quiet clock changes colour at the intended time and nothing
  else happens; the intended time is stored.
- 12: typing counts as use on the new-patient form, by a page script, and
  a page with an unsaved edit never refreshes itself.
- 14: a line the choice gave no speaker takes the check's label and stays
  shown unsure.
- 16: 6a from Start to Stop; nothing of 6b is built.

What was built (the app without the bench 9,130 lines, from 7,062 at 3c;
the tests 11,351 lines):
- schema version 4: patient, consultation, live_line, transcript_line,
  cds_pass, warning; model_call gains consultation_id, written by the
  door when a call is asked for a consultation.
- consult/live.py, the consultation as a class with named fields; one
  module each for the recording (a WAV written as the sound arrives, its
  header patched after every piece, opened for exclusive creation, R18),
  the transcript as shown, the passes, Stop in order, who spoke, the label
  check and the gate; patients/patients.py; consult/consultations.py (the
  rows).
- the pages: the new-patient form, the Start screen, the live page with a
  socket for the sound and the state, the stopping page with the
  who-spoke question, the final transcript page; three page scripts in
  their own files (live.js the connection and the sound, panels.js the
  table of handlers, use.js typing as use) and the worklet; every sentence
  in words.py, handed to the scripts as data.
- the label check's prompt is one file, openconsult/prompts/label_check.
  prompt.txt, sha256 of its bytes 262d1ef8...de557a as ruling 17 gives it;
  the bench reads that file now and its own copy is gone (spec 5.1); the
  frame around the lines, label_check.frame.txt, holds the bench's words
  (TRANSCRIPT:, then [n] and the words), sha256 44f10e08...1e0637, and a
  test pins the text sent against the bench's own builder.
- a consultation left live or stopping by the last run is carried on at
  the next start: nothing deleted, no row left live, Continue on the home
  page (review point 3).

The constants, each with its source:
- NEW_CHARS_FOR_PASS 150: v1's CDS_MIN_NEW_CHARS, characters of new final
  text, with the first pass on the first line; no clock interval.
- TOO_SHORT_WORDS 60: a design choice, a tenth of the shortest banked
  script (01, 667 words by the bench's parser).
- LOW_CONFIDENCE 0.60: v1's.
- The label check: 3,000 tokens and 120 s, the bench's figures.
- The alarm sameness rule: the same alarm while its actions' words are the
  same after the matching's normalise; the no-action state is one alarm
  while it holds. It decides only what the screen shows and which
  acknowledgement holds here. Stage 12 must look at it again before it
  decides what pauses Alba (R8, R29): a model that rewords an action
  would otherwise pause her again.

The speech choice of a consultation: Nemotron where installed, else the
WhisperX choice where the room check offers it and it is installed; no
cloud choice is chosen by the app before stage 9 (the statement of 7.3 and
the cloud mark do not exist yet).

Measurements, 20 Oct 2026, RTX 4090, v1 off, vLLM 0.31.0 started by hand
with the room of 3c, the Nemotron worker started by the app from a
throwaway data folder, the sound fed through the page's own path (the
socket, the capture message, pieces of 0.25 s at the speed spoken):
- The self-test clip (11 s, one speaker, two told): the worker ready in
  15.9 s on a warm cache (21.7 s cold); the first line on the page 2.5 s
  after the feed began; the three figures from the app's own audit line: word to page 2.14 s typical, pass 0.57 s typical, Stop to final 1.3 s. The label check answered in 0.44 s
  and called the lines unsure; the gate refused the transcript as too
  short (22 words) and said confidence was not measured.
- Recording 462 (script 01, 305 s, two readers; consent covers tests on
  this computer): word to page 2.23 s typical, pass 2.98 s typical (19 passes, 18 shown; one landed after Stop and was recorded, not shown; the walls 0.53 to 3.20 s), Stop to final 11.0 s, of which the label check on 94 lines took 7.0 s; the alarm fired on passes 2 to 15 and was quiet before and after; the check changed 23 labels; 22 lines shown unsure; one uncovered stretch of 2.2 s at 13.9 s; the speaker model gave one label only (S1), so the other reader's lines came through the answer as unsure and through the check as patient: the Nemotron finding of 5c, seen live.
- 613 tests, green three times before the last commit, 22.7 to 22.9 s,
  none skipped; the GitHub start check passed. No file over 600 lines, no
  function over 80. CLAUDE.md 98 lines. The private word check printed
  nothing before every commit. Nothing left the machine: the models were
  found in the hub's cache, nothing fetched; no key and no token was read;
  the engine folder and the Ollama service were not touched.

Made untrue by this stage: the home sentence, README's so far and
CLAUDE.md's running lines, fixed in this commit; 15.6's line that stage 2
has no page script is history, as it said it would be; the note of stage 3
that model_call rows are tied in stage 6 is now done; the bench's prompts
folder holds two prompts, not three, and the bench reads the label check's
from the app. One thing seen in passing, not touched: the Ollama service
on this machine answers as version 0.40.6 today, not the 0.33.3 of 15.8
ruling 39; the app chose vLLM, so nothing of 6a ran on it.

Departures from the plan: the proof ran before the documents commit, so
that the figures in this entry are real; the plan's test 36 (the lock
held off from Start to final) is pinned inside the R1 test of the Start
screen and the who-spoke page test, not as its own; the who-spoke stage
is not a spinning state, because it waits on the doctor.

For 6b: the final transcript rows are transcript_line with n, label,
unsure, changed_by_check and revised_by_service; the gate's refusal is
Consultation.final.refused and the warning rows; the stored loudness
(consultation.loudness) and the recording file are there for the player;
the last pass's lists are in cds_pass with shown = 1; the model line is
built by web/live.py; a label the doctor undoes is set with
Consultations.set_labels. The note prompt of ruling 3 is not written.

## 2026-10-15. The two carried prompts: the double quotes out, benched on vLLM

Built and run on 15 Oct 2026 in one session, after the owner and Cowork
read the two prompts word for word (spec 15.8, rulings 41 to 43). The plan
was reviewed by Cowork the same day (three points; all are in). The report
is PROMPTS_BENCH_REPORT.md in the private log folder.

What changed: every double quote came out of both prompts (two in the
assessment, fourteen in the alarm) and one sentence was added to each,
asking the model never to write one. The files are the spec's two blocks
byte for byte. sha256 of each as the loader reads it, less the final line
break: assessment 437d7f32b3b020f8757ce96fdcf31ae4b85aef0b949e56f81546b3e200e1c6bb,
alarm 1e05ffc8634b4093897ec53cd590111fbb2bdeac0abbd4462c8298f5582c9451.
The three frames and the two forms are untouched (ruling 43). The test
pins each file to its ruling's hash, prompts/loader.py holds the same two
in APPROVED, and a test pins that no prompt or frame holds a double quote.

The word check of stage 3 (15.7, ruling 3) now matches the prompt sent
against the approved hash, not v1's. The whole request is still compared
against v1's recorded hash, with v1's own prompt put back in its slot,
which is what still proves the form and every other part call for call.
v1's two texts are given with --v1-prompts and proven first against the
arm-start records of the v1 file; the approved texts given in their place
are refused with both hashes named. The counts are unchanged: 892 of 892
for task 5 and 3,146 of 3,146 for task 5b, 1,898 of 1,898 for each call
(143 + 182 + 598 + 975), mismatches 0.

The bench of ruling 43: vLLM 0.31.0 started as 3c starts it (the repack
at revision 2096d38d, context 16,384, the compact form of ruling 22 at
start, the room 1,400,000,000 bytes), all 16 cases, the 13 chains, the
two calls of a pass sent together; 3,796 calls, none failed, no chain
failed; thinking off in every request and no thinking text in any reply;
87 minutes. The marks by the repo's score tool, and the same by a private
count from the raw files that imports nothing of the bench:
- Temperature 0, which decides (ruling 18): H1 to H6 3 of 3 each; H7
  none. Candidate: yes. The typical pass of 495 2.72 s (chains 2.78,
  2.71, 2.72), the slowest 2.91, beside 5d's 2.73 and 3c's 2.78.
- Temperature 0.5, apart: H1 to H6 10 of 10 each; H7 missed on one chain
  of ten, script 10 B6, where one differential at one update named an
  ovarian torsion while saying the patient is male. Over all 13 chains the
  soft marks are 8 of 9: S12 missed on script 05, which fired in 9 chains
  against the mark of 4; the time marks met (2.94 s typical, 4.07 slowest).
- The three counts, beside the vLLM arms of 7 Oct (the together arm for
  the chains at 0, the thirteen-chain arm for 0.5 and the totals):
  replies cut by a stray quote 0 at 0 (7 Oct 0) and 0 at 0.5 (7 Oct 21 of
  2,920); no reasoning holds a double quote, and 384 of 3,796 hold a
  single one. Empty lists 0 at 0 (7 Oct 0) and 1 at 0.5 (7 Oct 0): script
  13 chain B2 at its last update, a whole reply with a full reasoning and
  every list empty, so the earlier list was kept (ruling 5). Alarms time
  critical with no action 12 at 0 (7 Oct 8 together, 10 one after another)
  and 57 at 0.5 (7 Oct 63): 69 in all against 73, every one in a whole
  reply.
- Kept by ruling 43's rule: yes. Every hard mark met at 0 with no failed
  chain, the cut replies fewer at 0.5 (0 against 21) and still none at 0.
  The form pattern held in reserve is not needed on this showing.

Measurements, 15 Oct 2026, RTX 4090, v1 off: 558 tests, green three times
before the last commit. CLAUDE.md 99 lines. The private word check printed
nothing before every commit. Nothing left the machine: vLLM ran with its
reach to the hub and its usage reports off; no key and no token was read;
the engine folder is unchanged but for the script's own run files, whose
13 Oct copies are kept in the log folder; the Ollama service is as it was.

Made untrue by this stage: CLAUDE.md's wordcheck line, fixed in this
commit. The line of the stage 3 entry below that the prompts are v1's
words exactly is history: from this commit they are the spec's approved
wording. The public engine-bench folder records 7 Oct's prompt hashes in
its arm.json files, which is right as the record of that bench; it is not
touched and not run again (ruling 43).

## 2026-10-13. Stage 3c: the engine setting

Built and run on 13 Oct 2026. The plan was reviewed by Cowork the same
day (three changes and five answers); all are in. The proof ran on the
one machine with the v1 service off and Funnel off. The report is
STAGE3C_REPORT.md in the private log folder.

The rulings it builds, one line each (spec 15.8):
- 30: on Linux with a suitable card the engine is vLLM first, Ollama the
  fallback everywhere; vLLM is asked on Linux only, and its room is set
  where it is started (1,400,000,000 bytes of cache for 16,384 tokens).
- 31: the two calls of a pass are sent together on every engine, as the
  pass's own way; the bench keeps one after another for its arms.
- 32: EmbeddingGemma 2 sits on the card when the first sum fits, else on
  the processor; nothing is loaded for it yet.
- 33: Nemotron is the speech choice on a shared card; the WhisperX choice
  is offered only when the second sum fits, else shown as not available.
- 35: all of it in one session, before 5e; the engine bench not run again.
- 36: three things read once at start, never during a consultation; one
  plain sentence for each decision on This machine, the figures in the
  audit log.
- 37: vLLM asked once with the short wait, then Ollama; the choice held
  for the run; a failed call fails and says so with no switch; both
  missing means Start is not offered (the element records it) and the
  app still runs; the app starts no engine.
- 38: each decision is a named element with a state, a reason and its
  figures; nothing is drawn.
- 39: Ollama stays at 0.33.3; nothing of the service changed.
- 40: the suite needs no card, no engine and no model; made-up ones stand in.

What was built (the app without the bench 7,062 lines, from 6,491; the
tests 10,004, from 9,537):
- llm/chat_engine.py and llm/vllm.py, moved from the bench: the vLLM
  engine behind the joint with the request of 7 Oct; the compact answer
  form is set where vLLM is started, so nothing travels in a request.
  The shared engine refuses a call only when the server's context is
  smaller than the call's; the bench's run command refuses an arm unless
  the server runs at exactly 16,384 (the plan review).
- llm/profile.py names the model for each engine in its one place:
  Ollama's own tag, the default, and the repack of ruling 7 on vLLM.
- llm/choose.py: the order of trying, the fit rule (answers, holds the
  model, context at least 16,384), and the stand-in engine when none is fit.
- settings/store.py: ollama_address and vllm_address (127.0.0.1:8172),
  fixed at start; no setting to pick an engine by hand.
- settings/decisions.py and settings/room.py: the three elements, the
  constants with their 5d sources (the language model 18,316 MiB on vLLM
  and 16,568 on the service, Nemotron 3,384, the WhisperX choice 2,452
  live and 9,464 at Stop, EmbeddingGemma 2 1,010, a margin of 1,000),
  the two sums, the programs on the card read with nvidia-smi, the app's
  own engines told apart by name (vllm, ollama, as 5d's sampler recorded
  them), one audit line for each element with the card's total and free.
- consult/cds_pass.py: run_pass sends the two calls at the same moment,
  the alarm first; bench/one_after_another.py keeps the other way.
- web: the language model row, the guideline search row and the speech
  choice row, from the held decisions, on a suitable card only (the
  Ollama lines of 15.7 became the one line); no engine asked at a view.
- bench/cli.py: run and repeat take --data-folder, refused as a result
  folder (R18), and the refusal exits 6.
- words.py: 20 new sentences and 2 changed (the language model row, the home page), drafts for the owner.

Decided in the plan review (Cowork, 13 Oct), as decisions of this stage:
the two context rules kept apart (at least for the app, exactly for an
arm); on a Mac, a small card or no card the three rows are not shown and
the elements are held in state; the audit log's lines at start are the
decisions, and three tests compare against them; the alarm is submitted
first and both calls are in flight at once; the test user's password of
the proof is a throwaway kept in the log folder only.

Measurements, 13 Oct 2026, RTX 4090, v1 off:
- 556 tests, 19.6 to 19.8 s, none skipped; green under Cowork's Windows
  tool (20.95 s). No file over 600 lines (the largest bench/shared/
  judge.py 527, unchanged), no function over 80 (the longest 64). CLAUDE.md
  99 lines. The word check of stage 3: 1,898 of 1,898 for each call
  (143 + 182 + 598 + 975), mismatches 0; the 121 calls a call of task 5's
  own script run also matched, 4,038 of 4,038 in all.
- A fresh Python with the base app alone (18 packages, no torch) starts,
  answers and stops; the GitHub start step as it is passed.
- On vLLM (started by the script copy with its room; 23.3 s to answer;
  18,212 MiB on the card, 18,912 in all): This machine said the language
  model runs on vLLM 0.31.0 with Gemma 4 QAT present, the guideline
  search on the graphics card, and the WhisperX choice not available
  because the card has no room for its pass at Stop. The sums on this machine:
  70 + 18,316 + 3,384 + 1,010 + 1,000 = 23,780 of 24,564 (784 to spare);
  70 + 18,316 + 1,010 + 9,464 + 1,000 = 29,860 (5,296 over).
- The three chains of 495 at temperature 0 through the app's pass,
  together, on vLLM: 33 passes, no call failed, H1 and H2 met in every
  chain (both first at pass 2); the typical pass 2.78 s (chains 2.79,
  2.81, 2.75), the slowest 3.08 s; beside 5d's 2.73 and the app's 5.11
  before 3c. The record carries vllm 0.31.0, the repack's name and the
  revision 2096d38d.
- With vLLM stopped: This machine said the language model runs on Ollama
  0.33.3, because vLLM did not answer at its address, Gemma 4 QAT
  present; the same two room sentences (sums 22,040 and 28,120). One
  chain of 495 on the service, together: 11 passes, no call failed, H1
  at pass 2 and H2 at pass 3; the typical pass 4.99 s, the slowest 5.34:
  the service queues the two calls, so nothing is gained there until it
  is set for two at once (OLLAMA_NUM_PARALLEL), the install advice of
  stage 15.
- The run command refused a result folder inside the repo and inside
  the test data folder, exit 6, nothing written.
- Nothing left the machine: vLLM ran with its usage reports and its reach
  to the hub off; no key and no token was read; the Ollama service is
  as it was, model for model and digest for digest; no model file or
  engine file in the engine folder changed. The private word check
  printed nothing before every commit.

Made untrue by this stage: CLAUDE.md's running lines (the engine order,
the room check, --data-folder on run), fixed in this commit; the
README's line and the home page's sentence, fixed in this commit; the
Ollama lines of 15.7 and the settings store's line about stage 3b, which
3c replaced as the details say. The 5d entry's one wrong sentence is
corrected above (2.77 to 3.29 s alone; 0.89 s on vLLM together with the
first EmbeddingGemma on the processor; at most 0.07 s between halves),
and the same in the 5d report. The two 5c entries moved to the archive.

Departures from the plan: the engine sentences went into words.py with
commit 3 and the room sentences with commit 5, not in one commit; the
language model's row on This machine came with commit 3, the two room
rows with commit 6.

For stage 15: the app does not start vLLM, so until the installer the
owner starts it by hand with the block in the report; on the Ollama
service as installed the two calls queue, so the gain of ruling 31 on
Ollama needs the service set for two calls at once; a vLLM whose process
name on the card held neither "vllm" nor "ollama" would be counted as
another program and as its own need, and the sums would put the
guideline search on the processor. For 5e and stage 6: the WhisperX
decision is parts.decisions.whisperx_choice; Start is offered only when
parts.decisions.start_offered. For stage 8: the guideline search's place
is parts.decisions.guideline_search. For stage 9: the three elements are
the data of the control panel of ruling 38.

Next: the owner's check at port 8001 (the steps are in the report), then
push; the GitHub check must be green on all three systems. Then Cowork
checks the report from the raw files.

## 2026-10-13. Stage 5d: the three models together on one graphics card

Built and run on 13 Oct 2026. The plan was reviewed by Cowork the same day
(five changes); all are in. A report only: nothing of the app changed, no
engine setting was built (R31), and the owner has no check of his own to
run for 5d. The report is STAGE5D_REPORT.md in the private log folder.

The rulings it answers, one line each:
- 15.8 ruling 29: the engine is chosen only after all three models have
  been tested together on the card; this is that test.
- 15.9 ruling 23: a setup works when it meets four lines (all on the card
  and nothing moved; no call fails and 495's hard marks hold; the typical
  pass less than 0.5 s longer than alone; the live transcript keeps up,
  less than 1.0 s more wait); not working names the first line missed.
- 15.9 ruling 24: EmbeddingGemma on the processor is a full arm, on both
  engines; a setup that fails with it on the card points to its twin.
- 15.9 ruling 25: both EmbeddingGemma models are tested; version 2 runs as
  a worker of the bench in an environment of its own, from a lock file.

What was built (openconsult/bench/shared, 1,783 lines; 1,289 lines of tests):
the 11 lists of names as a file, hashed and marked -text; the two ways to
an embedding (the service, with keep_alive and num_gpu 0 for the
processor; the worker of EmbeddingGemma 2 over the speech frames); the
searches every 5 s and the side reading of 250 public pieces; the watch of
Ollama's list, the engine's health and the card's programs; three switches
of the speech replay (the started file, the moment Stop was asked, a pause
before Stop); the judge of the four lines and the tables, the same bytes
twice; five commands, each refusing the repo, a data folder and the
recordings. The worker's environment is 63 packages at the versions in
its lock; pillow and torchvision are in it because the model's processor
imports them even text-only.

Measured, on the one machine, 32 setups between two sets of base lines,
then the way round on each engine (every figure of the card in MiB):
- Every setup with Nemotron works, 16 of 16, on Ollama and on vLLM, with
  either embedding model on the card or on the processor. Every setup
  with the WhisperX choice is not working at line one, 16 of 16: it runs
  live beside the other two (2,306 to 2,452 on the card) and runs out of
  memory at Stop, when its Stop models load (its pass at Stop reached
  9,464 with the language model off).
- The way round at Stop works on both engines: the language model is taken
  off the card when Stop is asked and put back after it. Ollama: unloaded
  in under a second, Stop 8.06 s, the chain after Stop 5.07 s typical.
  vLLM: the engine stopped in 1.0 s, Stop 8.08 s, the engine back in 23 s.
  Both met all four lines. Kept apart in the tables, never counted.
- Sharing the card costs, typical pass alone against shared with
  Nemotron: Ollama one after another 5.11 against 4.80 to 4.83; the
  private Ollama 3.76 against 3.84 to 3.93; vLLM one after another 3.45
  against 3.46 to 3.54; vLLM together 2.73 against 2.82 to 2.84. With the
  WhisperX choice live the cost is up to 0.28 s. No setup came within 0.2 s
  of the half-second line.
- The live transcript kept up everywhere: Nemotron's typical wait 2.23 to
  2.25 s against 2.18 to 2.20 alone; the WhisperX choice 3.29 to 4.03
  against 2.77 to 3.29 alone (the largest difference 0.89 s, on vLLM
  together with the first EmbeddingGemma on the processor), and the
  growth between halves never more than 0.07 s over alone.
- The base lines of the four ways were 0.00, 0.01, 0.00 and 0.09 s apart,
  all within the steadiness rule of 0.25 s. 1,132 searches, none late,
  none failed. No model was ever split or evicted. No call failed; the
  hard marks held in every chain.
- vLLM's room: --kv-cache-memory-bytes 1,400,000,000 gives a cache of
  16,531 tokens at a context of 16,384 (1.01x), and the engine takes
  18,212 of the card at start. A call of 15,002 tokens came back; 17,500
  and 78,000 were refused with the engine's own message; the two longest
  calls of 495 sent at once both came back. The largest pass of this run
  read and wrote 2,812 tokens; the public bench's largest, 4,104.
- The card at its fullest: 23,251 of 24,564 (vLLM one after another, the
  first EmbeddingGemma on the card, as Nemotron starts). The language model holds
  16,526 to 16,568 in the service, 17,246 to 17,288 in the private Ollama,
  18,212 to 18,316 in vLLM. Nemotron 3,172 to 3,384.
- EmbeddingGemma on the processor frees 1,083 (the first) or 1,010
  (version 2) of the card. A search of one list alone: the first 0.102 s
  on the card, 0.140 on the processor; version 2 0.064 and 0.105. In a
  setup, 0.105 to 0.159 on the card and 0.113 to 0.250 on the processor.
  250 pieces into vectors: the first 2.98 s on the card and 16.35 on the
  processor; version 2 0.36 and 16.54.
- The judge was wrong once and was fixed from the stored results: the
  worker of EmbeddingGemma 2 lives only while its searches run, which end
  with the chains, and the judge had read its planned exit as a model
  moved. The driver was wrong once too: its vLLM restart emptied the
  service two seconds after Stop, which cost the first try of vLLM's way
  round its first line; that step alone was run again with the driver
  fixed, and the first try is kept beside it. Both are in the report.
- Nothing left the machine: the workers' connection records hold only
  the bench's own calls to the service on this machine. No key and no
  token was read; the one fetch ran with no token. The Ollama service is
  as it was, model for model and digest for digest.

Made untrue: the sum of 13 Oct in ruling 24, that the three models on
vLLM are a few hundred MiB over the card, is a sum and not a measurement;
measured, they fit with Nemotron and either embedding model on the card,
1,313 to spare at the fullest. CLAUDE.md's running lines were shortened
to keep the file under 100 lines: the three app commands are one line,
speech-voice and speech-calls share a line, and the optional switches of
speech-voice, speech-drugs, speech-calls and speech-score are not shown
(their help pages show them). README.md's "so far" names the second bench.

Departures from the plan: the tidy-up of reads names utf-8 in five reads,
not four; the plan's commits 9 and 10 (the tables; the commands and the
sentences) became one, because the tables are what the judge command
writes; the sampler's two files and the load log are shared with the
proofs of Part 4, so their first lines are from before the run. The
suite: 521 tests in 19 to 21 s, none skipped, green under Cowork's
Windows tool. No size target was missed.

For the session on the engine choice: every Nemotron setup works on both
engines, vLLM together is the fastest way (2.73 s alone, 2.82 shared) and
Ollama one after another the slowest (5.11); the WhisperX choice needs
the way round at Stop on either engine, about 8 s with the language model
off and, on vLLM, 23 s more for the engine to come back, or a lighter
Stop. For the stage that builds the guideline search: the worker of
EmbeddingGemma 2 is cheaper on the card (1,010 against 1,083) and faster
(0.064 against 0.102 s a search; 0.36 against 2.98 s for 250 pieces); on
the processor both take about 16 s for 250 pieces, so an index is built
on the card. For the stage that installs: the search's form and the
passage's form are in bench/shared/searches.py, and a vector has 768
numbers in both models.

## 2026-10-11. Stage 5c, part two: what is done with the transcripts, and the full rehearsal

Built on 11 Oct 2026. The plan was reviewed by Cowork the same day (five
changes); all are in. The checks and the rehearsal ran on 11 Oct with the
v1 service off. The rehearsal is a rehearsal: no figure from it counts
(spec 13.4 rule 2; 15.9 ruling 6).

What was done:
- Fix one: the Nemotron worker's last word before a silence is passed on
  once the model has decoded WORD_CLOSE_S past its last token (a plain
  class, speech/nemotron/wordflow.py, loaded by path as the join is), so
  the line's own wait of 3.0 s can run in silence. The figure is 2.0 s,
  not the plan's 1.0: on the card the model gave one word of the clip its
  two tokens 16 frames (1.28 s) apart across two decoding steps, and one
  second could have cut it in two. The Stop reply's notes carry the counts
  that prove no word was split. The tied pair has its own stream and does
  not change.
- Fix two: the wait to first shown runs from the line's start; the true
  times serve every arm; the true start goes to the first line of a speech
  and the true end to its last (bench/speech/waits.py, tables.py). Part
  one's 18 results rescored: only the wait differs.
- The lines a model reads (bench/speech/model_lines.py): from the smallest
  timed pieces at Stop, two neighbours joined when the first does not end a
  sentence, both carry the same label and less than 1.0 s lies between; a
  piece never split; turns as v1 joins them; v1's two role words and
  Unknown (ruling 22); the words around a transcript exactly as the details
  give them, pinned byte for byte.
- The three jobs of the bench (bench/speech/jobs.py, prompts/): the
  owner's three prompts byte for byte, hashed before they are read and
  marked -text; the forms, the note's being v1's as it stands; the limits as
  named figures; through the door's one new method, ask_own, with the same
  limits, form check and record; the app's table of jobs untouched (the
  word check of stage 3: 4,038 of 4,038 before and after).
- The voice method (bench/speech/voice.py, voice/worker.py): the doctor's
  voice learnt from a listed recording marked voice_only, each line given
  its distance from that voice by pyannote's wespeaker model loaded by path
  with the hub's network off; the reading made on the bench's side from
  two figures around the pinned pipeline's clustering threshold (0.7046,
  a band of 0.1) and a line under 1.0 s unsure; the list gains
  doctor_voice and voice_only; the replay refuses a voice-only recording.
- Who spoke, four readings side by side (bench/speech/who.py): the choice,
  the label check, the voice, and together, each counted word by word.
- The UK drug list (bench/speech/druglist.py; speech-drugs): one month of
  the Prescription Cost Analysis fetched and made into a list of whole
  names, generic without salt and form words, brand from the front of a
  product that is not its own generic equivalent, split at a bracket, a
  slash, a plus and the words with and and; dressings, appliances and the
  two nutrition sections left out; the class codes counted, not leaned on.
- The three ways to spot a doubtful drug name and the three classes
  (bench/speech/doubt.py), the key facts (keyfacts.py), the notes' five
  counts and the chance (notes.py), the calls (calls.py) and the tables of
  part two (tables2.py), with the one scoring command taking the key-fact
  file and the drug list where part two's results are there.
- Three commands: speech-voice, speech-drugs, speech-calls; speech-score
  gains --key-facts and --drug-list (CLAUDE.md).

The rulings of spec 15.9 for part two, each in one line:
2. The three ways benched as a report only; nothing marks a name on a page.
   Done for the rehearsal.
4. The voice (D53) and the words (ruling 17) benched, together and apart;
   nothing built into the app. Done for the rehearsal.
15. The notes written twice from each page and twice from the script.
    Done.
16. A real drug that is not the one spoken counted, with the list, for
    every choice, as a whole name of the list. Done.
17, 18, 19. The three prompts byte for byte (sha256 pinned). Done.
20. The key facts applied by code; the lists are Cowork's. Done.
22. A turn with no speaker is Unknown. Done.
21. Part two as its own run, with the cycle of 15.3. This is it.

Decided in the plan review (Cowork, 11 Oct), as decisions of this stage:
a drug is a whole name of the list, never one word of a longer name; the
driver never loads the language model beside a speech model and marks the
calls failed if a worker is still alive; the short form n/7, n/52, n/12 is
days, weeks or months only when n is 24 or less; the voice figure is a
distance; the nearest entry is none when no entry meets a single group.
Decided while building: WORD_CLOSE_S is 2.0 s (above); foods are the
sections the drug file names Oral nutrition and Enteral nutrition (0913,
0914), not 0904; speech-drugs takes the recordings and data folders so it
refuses them; a failed call is failed and not refused.

Measurements, 11 Oct 2026, RTX 4090, v1 off:
- 451 tests, 16.4 s, none skipped. App code 6,464 lines without the
  bench (12,703 with it), tests 8,185. Largest file speech/nemotron/
  models.py, 516 lines; no function over 80. CLAUDE.md 99 lines.
- The two environments built into the working folder from the warm cache
  in 11 s and 1 s (7.2 GB and 5.5 GB); the two local self-tests passed,
  22 of 22 each, before the run and again after it. The word check of
  stage 3: 4,038 of 4,038 calls rebuilt exactly before and after the
  door's change.
- Fix one on the card: 60 s each of zeros, noise at -50 and at -30 dBFS,
  no line; the clip then 30 s of silence with no Stop until the end, 22 of
  22 words, the last line final 3.09 s after its end and 28 s before Stop;
  the largest gap between two tokens of one word 16 frames, no token after
  a close by time. Recording 477: the last word's line final 3.21 s after
  its end, 191 s before Stop (part one: at Stop, 194 s). The new Nemotron
  pages beside the old: 462 94 lines and 661 words on both, 0 words
  differ; 473 117 to 114 lines, 741 to 742 words, 3 differ; 477 51 to 50
  lines, 359 words, 0; the made recording 92 to 90 lines, 971 words, 0;
  the longest wait to final 3.2 to 3.4 s on every recording (the made
  recording 4.22 to 3.24).
- Fix two: part one's 18 results rescored with the new code, 3,838 leaves
  of scores.json differ and every one is under the wait; 36 lines of
  report.md, every one a wait. The least true wait to final is above zero
  on every arm; to first shown it reads below zero on the one-transcript
  choices (a line's first two words can stand in an earlier partial).
- The drug list: July 2026, 235,494,243 bytes, 533,087 rows, fetched in
  8 s; 3,801 names (2,679 of one word, 1,122 longer; 1,181 generic, 2,620
  brand) made in 5 s; 19 of script 19's 20 drug names in it.
- The minute of the doctor's voice: 39.3 s, 37.3 s of speech, peak -0.97
  dBFS, typical -22.3, no sample clips.
- The rehearsal (13:22 to 13:51, 29 min, nobody attending): Nemotron's
  four results in 23 min; the voice method on the five pages of the made
  recording in 6 s, and the plain not-run record on the nine pages of the
  old recordings; 64 calls in 6 min, 1 failed (the doubtful drug names on
  Nemotron's page of the made recording, cut at 1,500 tokens), 0 refused;
  the tables twice from the stored results, byte for byte the same. The
  connection records of the speech steps are empty. The card: Nemotron
  4,022 MiB, the voice worker 1,396, the language model 17,444 at its
  highest; never both at once.
- The calls: the label check median 9.9 s, longest 16.9; output median
  1,411 tokens, longest 2,665 of 3,000 (about 21 tokens a line, not the
  13 the limit was set from). The doubtful drug names median 0.6 s,
  longest 10.1 (the cut one). The notes median 4.8 s, longest 8.2; output
  median 736, longest 1,284. The notes from the scripts median 4.1 s.
- Read as a doubter (item 14): the scoring of figures counted a note's
  own turn citations and read 5-10 as 510, fixed in c03b5de (361 figures
  "not spoken" over 28 notes became 34); the tied pair's pages of 462 and
  477 carry one speaker label, so their notes were given one turn and
  cited turns that do not exist (every entry); on the made recording
  AssemblyAI wrote glipizide for gliclazide three times early on, and the
  language model then flagged the three later, right, gliclazide as
  doubtful and named glipizide as the medicine meant; the list way marks
  everyday words close to a brand (perfect, diabetes); a garbled name at
  a closeness of 0.72 is missed at the figure of 0.75; no reply was
  refused and no reasoning was cut.
- The private word check printed nothing before every commit. Nothing
  private is in V2: the private check's counts are all 0.

After Cowork's check, 11 Oct 2026 (STAGE5C2_FIX.md):
- A note's shorthand is read as words before a key fact or a drug name is
  looked for (a slash between words, a sign before a figure, 3x, a range,
  a hyphen read both ways), on both sides of a rule; the app's matching
  and every mark of part one stay as they are (6207dfd).
- The first table of part two says on how many pages a reading ran, and
  not run where it ran on none, and whether a drug written as another
  real drug reached the note, in how many of the notes (6488e7e).
- Cowork corrected five rules of the key-fact file (13-01, 01-04, 01-18,
  15-13, 19-23); the tables to read are stage5c2-rehearsal-tables-v4,
  made once with the three fixes, byte for byte the same twice.
- Windows, 13 Oct: one test removed the folder of calls with the made-up
  door's database still open. The fault was in the test; the app is unchanged.

Made untrue by this stage:
- CLAUDE.md, Running it: the three new commands and the two options;
  fixed in this commit. The README's line; fixed in this commit.
- V2_SPEC.md 15.9, the details of part two: WORD_CLOSE_S is 2.0 s, not
  the join's pause; the drug file's columns (27, ICB in place of STP, one
  new) and the lack of a class-code table on the portal's pages, so the
  rule tells generic from branded by the data; the licence sentence is not
  on the dataset page; the foods' sections. Cowork folds these in.
- The plan's figure for the card (18,000 MiB): the language model took
  17,444 MiB at its highest.

For 5d: the language model with its 16,384 context took 17,444 MiB
on the card; the voice worker under 1,396 MiB. For 5e: the two figures of
the voice method and the closeness figure of the list are drafts, to be
set again from the stored distances and marks on the new recordings; the
wait to first shown can read below zero against the true start on the
one-transcript choices (a line's first two words can stand in an earlier
partial), a limit of the measure to put right. For stage 6: the four
readings' counts on the old recordings say what the label check alone
does on a real voice, and the made recording's say nothing of the voice
method (a man's and a woman's machine voice).

Next: the owner's check (uv sync, then the four self-tests on his real
data folder), then push; the GitHub check must be green on all three
systems. Then Cowork checks the report from the raw files.

## 2026-10-11. Stage 5c, part one: the replay bench and the transcript marks

Built on 10 and 11 Oct 2026. The plan was reviewed by Cowork on 10 Oct
(ten changes); all are in. The checks and the rehearsal ran on 11 Oct
with the v1 service off. The rehearsal is a rehearsal: no figure from it
counts (spec 13.4 rule 2; 15.9 ruling 6).

What was done:
- The rule against words from silence looks as wide as a choice's times
  allow (ruling 12): Declares gains time_slack_s (Nemotron 1.0 s, the
  rest 0), refuse_quiet looks that far to each side and refuses only if
  the whole stretch is quiet; while sound is still being fed a stretch
  that reaches past it counts as not quiet, and at Stop nothing is still
  to come, so a quiet last line is refused for every choice. Two tests of
  5b feed more quiet sound before their made-up lines, same assertions.
- The matching of words lives in the app (speech/matching.py): capitals
  and punctuation ignored; apostrophes, then hyphens and split words, then
  numbers, then units, then the British and American spellings in one
  table made the same, in that fixed order; a slash between figures is
  over; a figure against its unit is split. The alignment classes each
  page word as heard, in place of a spoken word, or from nowhere.
- The check for missing speech (speech/missing.py; 11.5 rule 2; D45;
  ruling 13): five or more live words the transcript at Stop lacks; two
  seconds or more of sound above -30 dBFS (not yet measured on raw sound)
  that no line covers, quiet gaps under 0.5 s joined. Stage 6 shows it.
- The speech bench (bench/speech): the banked list and its reader (a
  checksum that differs, a name not listed or a list not whole is refused
  before any sound is read; consent held by code, ruling 14); the
  reference from a script with the cut and the notes; the replay through
  the door in 0.25 s pieces, each fed when its sound has ended, with
  everything the door gives kept, the moments, and the loudness windows;
  the marks (passages with or without a sign, words from silence, what
  the rule did, words that differ with negations and numbers, drug and
  test names as whole words with the bracket form, who spoke by best
  fit, the wait, how exact the times are, the signs counted); agreement
  against the script from the arms with a model of their own only, a
  word every arm left out still counting; the tables, byte for byte the
  same from the same results, never written over.
- The two arms of the bench (ruling 15): the tied Nemotron pair, v1's
  pairing on the 5b frame in the Nemotron environment, its late text
  changes kept in the result's notes and never sent as a revision; and
  WhisperX with v1's line, the line given to the live model only and
  hashed into every result. Neither is in the app's table of choices;
  the command refuses their names.
- The conversion of the sound's rate in the three local workers
  (speech/common/resample.py): scipy's own filter for a change by three,
  61 taps, Kaiser 5.0, its state carried across pieces; 16,000 or 48,000
  taken, any other rate refused.
- Three commands: speech-fetch, speech-run, speech-score (CLAUDE.md).
- The suite gains a guard on where recordings are kept (R18), with its
  twin. After Cowork's check the guard tells a changed file by the sha256
  of its bytes as well as its size and time: a coarse file clock gave a
  clean copy "DID NOT RAISE" on the twin once in two runs.
- A segment's speaker at Stop on a tie between two clusters is now no
  speaker (spec 15.9 ruling 4: unsure, never guessed), and the answer no
  longer follows the hash order (found by scoring the rehearsal twice).
- The bench's files are the same bytes on the three systems: the tables
  are written with "\n" line ends, and v1's line is marked -text in
  .gitattributes so Git never changes a byte of what is hashed (ruling 3).
- The GitHub check was red on Windows at 41025f2, in four tests only: a
  made-up script written in text mode no longer matched its checksum, and
  a path was compared as a string with a slash. The script is now written
  as bytes and the path compared by its parts. The owner's push is the proof.

The rulings of spec 15.9 for 5c, part one, each in one line:
12. The wider rule, with the figures as named constants; Nemotron's first
    word of the clip now reaches the page (it was refused in 5b). Done.
13. A passage is 5 words or more, a pause 2 s or more: in the marks. Done.
14. No old recording left the machine: the list says so for each, the
    bench refused the six cloud tries before any worker, the records are
    empty; the made recording (two machine voices, script 19) went to the
    two EU addresses. Done.
15. Six arms ran: the four choices, the tied pair, WhisperX with v1's line
    (the line byte for byte, hash c72f4adc...). The other extras are part two.
16. Drug names counted as whole words, the bracket form caught, names in
    v1's line apart; a wrong name that is a real drug is part two.
17 to 20. Part two. Nothing built.
21. Part one as its own run, with the cycle of 15.3. This is it.

Decided in the plan review (Cowork, 10 Oct), as decisions of this stage:
at Stop the wider stretch is cut at the end of the sound; the matching
lives in the app and the app never imports the bench; a piece is fed
when its sound has ended; a gap covers a passage by words and a stretch
by time, and a passage whose neighbours sit in one piece is unseeable by
a stretch; agreement is the same written word from every arm with a model
of its own, at least three, and a word every arm left out is not
agreement; the fixed order of the matching's steps; the tied pair's late
changes travel in the stopped reply's notes; the arguments reaching the
WhisperX models are recorded in the checks; the connection recorder sits
on the worker's Python from the driver's side (a sitecustomize named in
PYTHONPATH), with no code in V2.

Measurements, 10 and 11 Oct 2026, RTX 4090, v1 off:
- 400 tests, 16.0 s, none skipped. App code 6,328 lines without the
  bench (10,469 with it), tests 6,774. Largest file speech/nemotron/
  models.py, 500 lines; no function over 80. CLAUDE.md 99 lines.
- The two environments built into the working folder from the warm cache
  in 11 s and under 1 s (7.2 GB and 5.5 GB); every model found at its
  pinned revision, nothing downloaded; the tied pair's 3.5 model found
  in the shared cache at v1's revision ea30d66d (2.37 GB).
- The four self-tests on the working folder passed, 22 of 22 each.
  Nemotron's first word, And at 0.08 to 0.16 s, was accepted (5b: refused).
  The WhisperX models received no initial_prompt, prefix or hotwords; the
  arm with v1's line gave the line to the live model and nothing to the
  pass at Stop. No local worker opened a connection or looked up a name;
  each cloud worker reached its EU host and nothing else.
- Silence (60 s each of zeros, noise at -50 and at -30 dBFS, measured
  -inf, -49.5 and -29.6 dBFS): none of the four local arms wrote a word,
  live or at Stop; nothing to refuse.
- The conversion, in both environments: a 1 kHz tone at -20 dBFS came
  through at -19.99; a 12 kHz tone came through at -87.3 (67 dB down),
  the loudest bin below 8 kHz at -84.3 dBFS (4 kHz); lengths equal. The
  clip at 48,000 through the four local arms: 22 of 22 live and at Stop
  on three; the tied pair 22 at 48,000 and 21 at 16,000 (American for
  Americans).
- The three old recordings became WAV with flac -d (MD5 verified) and
  their samples equal ffmpeg's independent decode. The made recording:
  361.5 s, peak -0.75 dBFS, typical -21.6, no clipped sample, pauses at
  -75 dBFS or quieter; its cut runs to speech 8 at 56.7 s.
- The bench refused, before anything was fed: a wrong checksum, a file
  not listed, a result folder in the repo, in the data folder and where
  recordings are kept; a result asked for a second time; six cloud tries
  on old recordings and the cut, with empty connection records.
- The rehearsal (00:37 to 02:23, 1 h 45 min, nobody attending): six arms,
  18 results, every arm exit 0, no failure; every result carries the
  list's checksum; the cloud arms sent 361.47 s each (the made recording)
  and nothing else; the local workers' connection records are empty; the
  card peaked at 10,309 MiB. No arm wrote a word into silence that the
  rule let stand; no real word was refused; the one refused line (one
  word, Speechmatics, in a pause) was invented. Two passages missing with
  no sign, both on the tied pair, which is not in the app. Nemotron let
  nine invented words through by looking wider; its diarisation found one
  cluster only on two of the three old recordings. WhisperX's one
  segment end 2.9 s early made a false sign. In 477's three minutes of
  digital silence no arm wrote anything; Nemotron's last line stayed
  pending until Stop (194 s). v1's line changed no drug-name figure.
  No figure counts; the report in the log folder has them all.
- Scoring the same 18 results twice gave two different tables (who
  spoke on 477): a segment's speaker at Stop came from a set, and a tie
  followed the hash seed. Fixed in turns.py: on a tie, no speaker. Scored
  again twice after the fix, byte for byte the same; on 477 the two
  WhisperX arms moved ten words from the right speaker to no speaker,
  and no other figure in the tables changed.
- The private word check printed nothing before every commit. The two
  keys' values appear in no file of LOGS newer than the start marker, in
  the working tree or in the commits (counts 0).

Made untrue by this stage:
- CLAUDE.md, Running it: the three bench commands; fixed in this commit.
  The README's line; fixed in this commit.
- V2_SPEC.md 15.9, the details of 5c: "sound that has not been fed yet
  counts as not quiet" now holds while sound is still fed, and at Stop
  the stretch is cut (plan review change 1); the agreement rule counts
  only the arms with a model of their own and a word every arm left out
  is not agreement (change 5); the tied pair's late changes travel in
  notes (change 7); the matching lives in the app (change 2). Cowork
  folds these in.
- The plan's figure for the card (9,000 MiB): the rehearsal peaked at
  10,309 MiB, during WhisperX's Stop on the made recording.

For part two: the key-fact lists and the UK drug list (spec); the tied
pair's late changes (9 lines over the four recordings, 8 of them on the
made recording, no word lacking on the page); the arms' times beside the
figures of the wider rule (Nemotron's speech ends up to 1.33 s late, 3 of
84 beyond its 1.0 s; the tied pair's starts up to 1.09 s late; the exact
choices within 0.5 s but for WhisperX's one segment end 2.9 s early); the
signs (one right, three false, each explained in the report; the -30 dBFS
figure of the check has not been measured on raw sound, and a recording's
quiet words sat under it where a passage went unsigned); whether a
pending line should close after some seconds of silence (owner).

Next: the owner's check (uv sync, then the four self-tests on his real
data folder), then push; the GitHub check must be green on all three
systems. Then Cowork checks the report from the raw files, and the prompt
for part two is written.

## 2026-10-10. Stage 5b: the Nemotron choice and the two cloud choices

Built on 10 Oct 2026. The plan was reviewed by Cowork the same day (nine
changes and one addition to Part 4); all are in. The checks on the card
and against the two services ran on 10 Oct with the v1 service off.

What was done:
- Three more speech choices behind the door of 5a (openconsult/speech):
  Nemotron on the card, Speechmatics and AssemblyAI through their EU
  addresses. Each is proven by the self-test of 5a, each command names
  its choice (--choice), and This machine has one line for each.
- The door: a choice whose labels are live is told the number of
  speakers at open and the number goes to the worker; a choice with one
  transcript gets at Stop every line the door already gave, with the
  last ones made final, from the door's own record by id (11.1). Stop
  never refuses over a count that differs from the one at open: both
  counts are recorded (the last words are said at Stop). A revision
  from a service changes a label and nothing else, and never costs a
  line. New failures by name: no_key, key_refused, no_credit,
  no_internet, service_down, limit_reached, address_refused,
  connection_lost. The WhisperX choice behaves as before.
- The keys: one module (settings/keys.py) reads SPEECHMATICS_API_KEY
  and ASSEMBLYAI_API_KEY from the process environment, then from .env
  in the data folder; a key goes into its own worker's environment and
  nowhere else, and every worker's environment has every other key's
  name taken out. .env.example is committed with empty values.
- The cloud frame (speech/common/cloud.py), on websockets 17.2, the one
  library added to the base app: the EU address is a named constant,
  dial refuses any other before a connection, main takes no argument
  and reads no environment value for it; the certificate and the host
  are checked by the library's default context with no argument that
  could weaken it; a dead line is noticed within 50 s (ping 20, pong
  20, close 10, the library's own defaults) and is connection_lost;
  nothing reconnects. A made-up service on loopback stands in for both
  services in the suite; the suite never reaches the internet.
- Speechmatics: StartRecognition with the enhanced model, the medical
  domain, speaker diarization, partials on, the session's rate,
  max_speakers from 2 up, no additional_vocab. One line per run of
  label from an AddTranscript; UU is no speaker. EndOfStream, then
  EndOfTranscript. The service sends Info (its usage and its region)
  before RecognitionStarted; the worker reads past it.
- AssemblyAI: the parameters in the query, model universal-3-6-pro
  named, speaker_labels, domain medical-v1, max_speakers as given, no
  keyterms_prompt, no format_turns (the model always formats). The
  Begin echo is checked field by field; a field the echo does not carry
  is recorded as not echoed. A Turn that ends is one line; PENDING and
  UNKNOWN are no speaker; a SpeakerRevision gives id and label only.
  Terminate, then Termination. A wrong key is answered after the
  handshake with an Error frame (1008) and a close.
- Nemotron (ruling 8): one worker, one environment built from a
  committed lock with NeMo at v1's commit 1688cc3d, torch 2.12.0 from
  PyPI, Python 3.12. The English model alone writes the words at the
  revision and the setting of Task 17's third arm ([70, 13]); the
  speaker model beside it, at v1's revision, in the Low latency row of
  its card (1.04 s). Each has its own features (v1's splice), chunker
  and cache; nothing of v1's pairing. The join (nemotron/join.py) is a
  plain function: a word that no stretch covers, or that two speakers
  cover equally, has no speaker; a line closes at a sentence's end, a
  change of speaker or a pause of 1.0 s, or by time at 3.0 s.
- Carried from 5a: the home page's line; a death's reason is one plain
  sentence (codes stripped, traceback and warning lines skipped, a cut
  first line of the log window dropped, a library's own log lines and a
  worker's [note] lines never taken); the worker-side frames shared by
  every worker folder (speech/common/frames.py). Eighteen comments
  that cited private plan reviews now give their reason (ruling 11).

The rulings of spec 15.9 for 5b, each in one line:
8. The English model alone writes the words; the speaker model only
   says who spoke; item 6 proved the words identical with and without
   it; the join can change no word. Done.
9. The EU address only, medical on, labels live, no word list: pinned
   word for word against the made-up service and proven on the real
   connections (items 11 to 13). Done.
10. AssemblyAI stays; what it keeps is for the bench report and stage
    9. Nothing built; the self-test's sentence says the clip leaves.
11. The tidy-up commit opened the stage. Done.

Decided in the plan review (Cowork, 10 Oct), as decisions of this stage:
the number given at open is sent to AssemblyAI as max_speakers as given
and to Speechmatics from 2 up, with no headroom; a label beyond a number
a service could not be given stands as the service gave it; Stop never
refuses over a count; a revision never costs a line; a worker holds its
own key and no other; the certificate is always checked; the dead-line
figures are the library's own; AssemblyAI's text is formatted without
format_turns (its migration page); the home page's line is the review's
draft; the Nemotron environment is not Task 17's (Python 3.12 and torch
from PyPI here; 3.13 and NVIDIA's index there), the model, revision and
setting the same. Decided while building: a field the Begin echo does
not carry is not a difference (it echoes no max_speakers); the workers
log the opening sent and the first reply as [note] lines.

Measurements, 10 Oct 2026, RTX 4090, v1 off:
- 346 tests, 16.1 s, none skipped. App code 5,864 lines without the
  bench, tests 5,492. Largest file speech/nemotron/models.py, 497
  lines; no function over 80. CLAUDE.md 99 lines.
- The Nemotron environment: 159 packages locked, 156 installed on
  Linux, 5.5 GB, built in 22 s from a warm cache; the second run
  audited and changed nothing in 0.3 s. Both models found in the shared
  cache at their pinned revisions, none downloaded.
- Nemotron self-test passed: 21 of 22 words live and at Stop (the same
  lines). The first word, And, came at 0.08 to 0.16 s, in the clip's
  opening silence, and the rule refused it at -43 dBFS: the model's
  frame times can run ahead of the first word. Load 6.9 s, then the
  warm-up. Lines 2.19 to 3.18 s after their last word; Stop 0.04 s; the
  slowest step 0.18 s. Four lines of 4, 2, 7 and 8 words. The card's
  highest sample 4,321 MiB. The English model alone gave the same 22
  words, word for word. Silence and noise (zeros, -50, -30 dBFS, 60 s
  each): no word, nothing to refuse. The connection record was empty.
  Killed mid-clip: died with the exit code, no second start, a new open
  worked.
- Speechmatics self-test passed, 22 of 22; open 0.1 to 0.16 s; a line
  4.7 to 4.9 s after its last word (the service's default max_delay);
  Stop 0.18 s; 11 lines (ten of one word, one of twelve), every word
  S1, every confidence 1.0; RecognitionStarted after an Info with
  region eu. AssemblyAI self-test passed, 22 of 22; open 0.85 s; lines
  1.2 and 2.1 s after their last word; Stop 1.1 to 1.4 s; 3 lines (5, 2
  and 15 words) with confidences 0.994, 0.705 and 0.981; the middle
  line PENDING live and revised to A at Stop. The connection records
  hold only the EU host's lookup and connection, three lines each.
  Silence and noise, 180 s to each: no word. A wrong key: Speechmatics
  HTTP 401, AssemblyAI an Error frame 1008; both the plain sentence,
  one attempt. Killed mid-clip: as Nemotron. Sound sent: about 234 s to
  Speechmatics, 218 s to AssemblyAI, the clip and made sound only.
- The keys' values appear in no file under the working data folder,
  the log, the plan, the report or the repo (counts 0).
- This machine on the working data folder: Nemotron installed and
  passed, Speechmatics passed, AssemblyAI passed, each with its date.
- The WhisperX self-test on 5a's folder passed with this code, 22 of 22.
- The private word check printed nothing before every commit.

Made untrue by this stage:
- CLAUDE.md, Running it: --choice on the two commands; the README's
  line. Both fixed in this commit.
- V2_SPEC.md 15.9, the details of 5b: "the number is given to the
  worker" holds, but a service may not take it (Speechmatics below 2)
  or may not echo it (AssemblyAI); the list of new failures lacks
  connection_lost; a line now has an id; the Begin echo rule is as
  decided above. Cowork folds these in.
- The plan's figure for the Nemotron card memory (4,000 MiB) was met
  (4,321 at the highest sample, with the clip; 5a's WhisperX took 7,600).

For stage 6: a cloud worker's connection is opened at the door's open,
so Start pays 0.1 to 0.9 s; a dead line is noticed within 50 s; the
Nemotron English model's first word can be timed in silence before it,
so the rule may refuse a real first word; AssemblyAI's labels come
PENDING for a short turn and are revised at Stop; Speechmatics gives
one line per word early in a session.

Next: the owner's check (install-speech --choice nemotron, the four
self-tests, the app on 8001: This machine shows the rows), then push;
the GitHub check must be green on all three systems. Then the 5c
brainstorm.

## 2026-10-10. Stage 5a: the transcription door

Built on 9 and 10 Oct 2026. The plan was reviewed by Cowork on 9 Oct
(seven changes) and the build again at the gate for the card (six
changes); both are in. The checks on the card ran on 10 Oct with the v1
service off.

What was done:
- One door to transcription (openconsult/speech): open at the sound's
  rate, feed, stop with the number of speakers given. Every call gives
  lines of text, each with a speaker or none, a start, an end and a
  confidence or none (11.4), or a failure with its reason: not
  installed, died, no answer, worker error, bad reply, no session,
  session open, rate not supported, bad speakers. It never raises into
  the app, and tries nothing else (10.4). Every result carries the stamp:
  the choice, its models with their revisions or checksums, and its
  library versions (R20).
- The rule against words from silence, in the door, as a plain function:
  the loudness of every piece fed, in 100 ms windows on the session
  clock; a line is refused when even its loudest window is at or below
  QUIET_DBFS = -40 dBFS. It runs on live lines, on the text not yet
  final, on the last live lines made final at Stop, and on the raw
  segments before the merge. What it refuses is kept and marked.
- The worker frame: v1's frames kept word for word, a reader thread in
  place of select, each start with its own queue and event; a made-up
  worker runs as a real subprocess in the suite on the three systems.
- The first choice, WhisperX with pyannote, as a worker run only by its
  own environment's Python: the live stream on faster-whisper
  distil-large-v3 (v1's buffer and commit margin), and at Stop the
  live buffer transcribed once more so the last seconds are final, then
  WhisperX large-v3 with word times and pyannote 3.1 with the count
  given. No text is given to any model. The merge of raw segments into
  turns is a plain function in the base app; raw segments are kept as
  they came, flagged refused or not.
- The environment lives in the data folder, built from the committed
  lock file by openconsult install-speech, which then finds or fetches
  every model at a pinned revision or checksum. The worker runs with the
  hub's network off and loads from disk only; the voice activity model
  is loaded by path, not by name. No model downloads without a click.
- The self-test: the clip in 250 ms pieces at real time, Stop with one
  speaker, at least 20 of the 22 expected words in order, live and at
  Stop. openconsult self-test runs it; the result is stored in the new
  table speech_self_test (version 3); This machine shows the two rows
  on a suitable card.
- The base app gains no library. NOTICE gains the environment's direct
  libraries, the models it fetches, and the clip.

The rulings of spec 15.9, each in one line:
1. Two hard marks for a speech choice: the bench of 5c and 5e. Nothing
   built; the rule against words from silence is the app's side of the
   second mark.
2. A misheard drug name is marked, never corrected silently: stage 6
   and the bench. Nothing built.
3. No speech model is given a line of drug names: v1's line is not
   carried; the record of item 8 shows no prompt, prefix or hotwords.
4. An unsure line is shown as unsure: stage 6. Nothing built.
5. Two cloud services enter the bench: 5b. Nothing built.
6. Stage 5 in five steps; this is 5a. Done when This machine says the
   choice is installed and the self-test passed: it does.
7. The sound as the microphone gives it: the door takes the rate with
   the session (the new recordings are 48 kHz); the real worker takes
   16,000 in 5a. Conversion is 5c's.

Decided in the plan review of 9 Oct (Cowork), as decisions of this stage:
the models are fetched at install, never by the worker; the sound's rate
travels with the session; the last live lines are made final at Stop;
no made-up confidence, so a turn with no scored word has none (v1 gave
0.5: the gate of stage 6 must expect none); no test for a control a
later stage builds; the archive is archive/HANDOVER_ARCHIVE.md; the
clip's source is proven (whisper.cpp's sample, identical by checksum).
Decided at the gate (Cowork): the pass at Stop asks the network nothing;
a second open never throws sound away; a count below one is refused by
the door; the stamp says only what is known (pyannote's inner models are
stamped with the revision their main ref loads, read from disk); names
and comments cite what they pin; the worker's log never holds what was
said (its libraries held to warnings and above).

Measurements, 10 Oct 2026, RTX 4090, v1 off:
- 255 tests, 6.4 s, none skipped. App code 4,063 lines without the
  bench (6,138 with it), tests 4,165. Largest file
  speech/whisperx/models.py, 399 lines; no function over 80. CLAUDE.md
  99 lines.
- The environment: 123 packages locked, 119 installed on Linux, 7.2 GB,
  built in 10 s from a warm uv cache; the second run audited and
  changed nothing in 3.0 s. Every model found in the caches, none
  downloaded. Every library permissive except the nvidia-* wheels
  (NVIDIA's proprietary CUDA licence).
- The self-test passed: 22 of 22 words live and at Stop. The worker
  loaded in 2.9 s. The one live line that was final before Stop came
  3.0 s after its sound ended; the last line was made final at Stop in
  0.07 s. The pass at Stop took 2.1 s: load 1.0, transcribe 0.3, align
  0.5, diarise 0.3. Nothing refused. The card's highest sample 7,600 MiB
  (every 2 s). A second run with every connection and name lookup in the
  worker recorded: the record was empty. The worker's log holds none of
  the clip's words.
- Silence: 60 s of zeros, of white noise at -50 dBFS and of white noise
  at -30 dBFS, live and at Stop: neither model wrote a word, so the rule
  had nothing to refuse, the -30 dBFS noise included. Measured levels
  -inf, -50.0 and -30.0 dBFS. A measurement for 5e, not a pass mark.
- v1's 445 figure, the source of the threshold, was an RMS over each
  filler line's whole span; the rule uses the loudest 100 ms window of a
  line, which is the stricter measure for refusing.
- No text to a model: the live model's transcribe is called with
  language en, beam 5, vad_filter, no condition on previous text and
  nothing else; every prompt built is the bare start sequence (start of
  transcript, English, transcribe; plus no timestamps for WhisperX), with
  prefix None and hotwords None; WhisperX's options carry initial_prompt
  None, prefix None, hotwords None.
- The worker killed mid-clip: the next feed failed with died, the exit
  code and the log's last line; feed and stop after it said no session;
  no second worker was started; a new open loaded a new worker and the
  whole clip went through.
- The private word check printed nothing before every commit.

Made untrue by this stage:
- CLAUDE.md, Running it: the two new commands; the archive's path. The
  README's line. Both fixed in this commit.
- V2_SPEC.md 11.1 and 15.9 say the pass at Stop runs on the recording:
  in 5a the worker keeps the sound it was fed and runs the pass on that;
  stage 6 may hand it the file. 15.9 says the library versions are v1's:
  the speech libraries are, and 43 helper packages resolved newer. The
  spec is silent on the self-test's pass rule (20 of 22) and on the
  rate carried with the session. Cowork folds these in.
- The plan's figure for the threshold on raw sound is still owed to 5e.

Next: the owner's check (install-speech, self-test, the app on 8001:
This machine shows the two rows), then push; the GitHub check must be
green on all three systems. Then the 5b brainstorm. For stage 6: the
gate must expect a confidence of none; the worker's log and the sound
the worker keeps belong to no consultation yet.

## 2026-10-07. Stage 3b: the engine bench

Built over 6 and 7 Oct 2026 and published on 7 Oct, after the owner ruled
that the bench of 7 Oct is the one public bench (spec 15.8, ruling 24).
The two local publish commits of the first bench came out of the history
first, in one rebase, with a bundle of the repo kept outside it.

What was done, 6 Oct:
- Two small items first. An empty list keeps the earlier list: when an
  assessment reply fits its form but its list of differentials is empty,
  and an earlier list exists, the pass gives the earlier entries whole,
  says that the list was kept, and hands the same names to the next pass.
  The record still holds the model's own reply. At the first pass empty
  stays empty. And the terminal's second line now says the browser will
  open by itself; the old line stays for --no-browser.
- The pass is three plain functions: the two messages, the sending, the
  settling. run_pass calls them in the same order and behaves as before.
- Two more engines, llama.cpp and vLLM, as modules of the bench behind
  the joint of stage 3 (bench/chat_engine.py, llamacpp.py, vllm.py). The
  bench command takes the kind of engine, its address and the name it
  knows the model by. The app cannot reach them and has no switch for
  one; a test in a fresh Python proves it. No setting was built.
- In the bench: the two calls of a pass sent together; the repeat test;
  the exporter, which writes an arm's public form and never writes over
  a published file; and the marks worked out again from published
  replies (score --replies).
What was done, 7 Oct:
- Candidate means ruling 18: every hard mark met on the chains at
  temperature 0, read from the data and never from a chain's name, and
  none of them failed. The chains at 0.5 are a stress test, counted the
  same way and reported apart. The 18 marks over 13 chains do not change.
- bench/figures.py and the command openconsult-bench figures: the rules
  of 7 Oct in the repo's own tool. The typical pass of a round, Rule B at
  half a second in every round, the steadiness of the day on Ollama's own
  rounds, the tokens written and the time for each token, and the counts
  from the replies: failed chains, replies cut mid-sentence, empty and
  kept lists, time critical with no action, the first alarm, the same
  answer in every chain at 0. It works from the public folder alone and
  gives the same figures from the private result folders. The rounds and
  the arms' roles are data (engine-bench/rounds.json). Every figure in
  seconds is rounded half up from the milliseconds, once. The compare
  command, its line of 1 second and the 13-chain candidate went.
- The exporter takes the card's memory over an arm's own steps (--steps),
  because the arms took turns through the day.
- Published in engine-bench: the report, how the bench was run, the
  cases, the six arms of 7 Oct, rounds.json, the tool's figures as data,
  the machine's figures as small data files, and bench-of-6-oct with the
  two kept parts of the first bench. 71 files, 4.2 MB.
- No library added. NOTICE has nothing to add.

The rulings of spec 15.8, each in one line:
1. Every prompt a model reads is put to the owner word for word. No
   prompt changed; the two hashes are as v1's.
2. The engine bench is published. Done: engine-bench.
3. The v1 service is off. Nothing to do here.
4. What the plan review of stage 3 settled is in the spec. Nothing here.
5. An empty list keeps the earlier list. Done, in the pass.
6. Showing the app somewhere else: stage 6's brainstorm. Nothing built.
7. The vLLM arm ran the repack by xbill9, at its fixed revision. Done.
8. The calls of a pass are also sent together, as a measurement. Done.
9. Does an engine give the same answer twice: the repeat test, 6 Oct. Done.
10. What counts as faster, as first fixed. Replaced by 17 and 18.
11. Every case the bench reads is published. Done.
12. The words in the terminal at the start. Done.
13. The together arm on Ollama ran on a second Ollama process. Done.
14. Ollama runs llama.cpp inside it. Said in the report.
15. The two travel cases are published unchanged, with a note. Done.
16. The push was held and vLLM got a second arm, with the switch. Done.
17. Faster means half a second, in every round. In the tool.
18. Temperature 0 decides who is a candidate. In the tool.
19. The full bench ran again on 7 Oct. Done.
20. The together arms ran the three chains at temperature 0. Done.
21. Three rounds, the order rotating; steadiness on Ollama. Done.
22. vLLM ran with the switch only; two figures per engine. Done.
23. The first bench waited for the second. Done.
24. One public bench, the bench of 7 Oct. Done.
25. What the public folder holds. Done, as written.
26. Anyone can rerun the figures: openconsult-bench figures. Done.
27. How the two commits came out: bundle, then one rebase. Done.
28. The first lines of the report in the owner's words; the docs script
    checks each figure in them against the tool. Done.

Decided in the plan reviews (Cowork), as decisions of this stage:
- 6 Oct: the kept list holds the earlier entries whole, marked kept; a
  failed assessment call is not an empty list. vLLM 0.31.0 and llama.cpp
  v0.6.0, the newest on the day. In the repeat test the earlier list came
  from the reference arm's chain A1. Nothing public names a path, a user
  or a host; the word check reads the unpacked text of each packed file.
- 7 Oct: the card over an arm's own steps is the pooled median. A reply
  that did not end ok or cannot be read as its form is counted apart,
  never as cut. A difference below zero is written as longer. The kept
  files of 6 Oct are as written then, and the note in bench-of-6-oct says
  what candidate meant that day. No figure from an arm that is not in
  the folder. Seconds are rounded half up from the milliseconds, once.

For stage 6:
- Whether the screen keeps the earlier list through a failed assessment
  call is the owner's ruling then. Nothing is built for it.
- Sending the two calls together shortens the pass on every engine, but
  the alarm itself comes back later (1.46 s against 1.12 s on Ollama),
  and on Ollama it needs OLLAMA_NUM_PARALLEL=2, which the service does
  not set. The app still sends one after another.
- The stray quote (ruling 16) goes to the session on the two carried
  prompts. The engine choice has a brainstorm of its own: a compact form
  for Ollama or llama.cpp, and the speech model beside the language model
  on the card, were not tested.

Measurements. The bench's figures are from engine-bench/README.md.
- 199 tests, 4.5 s, none skipped (191 before). App code about 2,260 lines
  without the bench; the bench 2,064; tests 3,190. Largest file
  bench/figures.py, 407 lines. CLAUDE.md 99 lines.
- The run of 7 Oct: 768 chains, 14,016 calls, every call ok, no chain
  failed; 07:17 to 15:25, nobody at the desk, the screensaver never seen
  in 487 minutes.
- Every hard mark met on every engine at both temperatures. Over 13
  chains llama.cpp missed two soft marks (S10 13, 9 and S14 6).
- The typical pass of 495 by round, one after another: Ollama 5.13,
  5.07, 5.12 s; llama.cpp 5.12, 5.12, 5.12; vLLM 3.56, 3.47, 3.43. Sent
  together: 3.76, 3.76, 3.75; 3.83, 3.81, 3.85; 2.78, 2.78, 2.77. The day
  was steady: Ollama's rounds 0.06 s apart.
- Rule B: vLLM faster by the rule, 1.57, 1.61 and 1.69 s shorter than
  Ollama one after another and 0.98, 0.99, 0.98 s shorter together.
  llama.cpp not faster either way (0.01 shorter to 0.05 longer; 0.07 to
  0.10 longer together). Every together arm is more than 1.25 s shorter
  than Ollama one after another in every round.
- At temperature 0 vLLM wrote 254,979 tokens against 319,170 on Ollama
  and 325,947 on llama.cpp (20 % fewer), at 5.33 ms a token against 6.44
  and 6.52 (17 % less). About half of its gain is the switch.
- Replies cut mid-sentence at 0.5: Ollama 23, llama.cpp 35, vLLM 21 of
  2,920; at 0: 0, 6, 0. The vLLM arm of 6 Oct without the switch: 14
  chains failed, all at 0.5. Time critical with no action: 65, 29, 73.
- The same answer in all three chains at 0: 16 of 16 cases on Ollama
  and llama.cpp, 0 on vLLM. The repeat test of 6 Oct, sets of ten all the
  same, of 12: Ollama 2; llama.cpp 3, and 12 with its prompt cache off;
  vLLM 0, and 10 with batch invariance on.
- The card, pooled over each arm's own steps: Ollama 17,139 MiB (70 %),
  llama.cpp 15,591 (63 %), vLLM 23,137 (94 %, its fixed share). Starts:
  llama.cpp 2.0 s, vLLM 25.8 s; Ollama's first call with the model not
  loaded 3.4 to 3.5 s.
- Empty lists: 3 on Ollama, each kept, all at 0.5; none elsewhere.
- The private word check printed nothing before every commit but the
  published folder's, where its 61 lines are all in case and reply files
  and equal the list Cowork read at the gate.

Made untrue by this stage:
- CLAUDE.md, Running it: the bench commands, now with figures and export
  and the kinds of engine. README: the line that points to engine-bench.
  Both fixed in this commit.
- V2_SPEC.md 15.8, the details of 6 Oct: the reference arm is not
  published (ruling 25 says so); compare.json and compare.md no longer
  exist; the typical pass of ruling 10 is replaced by that of 17. Ruling 7
  and 15.7 ruling 5 were corrected by the owner on 6 Oct. 15.8 ruling 24
  gives the card as 23,137 and 17,139 MiB: that is the pooled median over
  the arm's own steps, which the tool and the exporter now use.
- V1_LESSONS 9.1 says temperature 0 with a fixed seed is not
  reproducible. On 7 Oct it was, on Ollama and llama.cpp, on 16 of 16
  cases over three chains hours apart; on vLLM it was not.

Next: the owner reads the report and pushes; the GitHub check must be
green on all three systems. Then, if he wishes, his answer to issue 1 in
his own words. Owed before stage 6: the session in which the owner and
Cowork read the two carried prompts word for word.

## 2026-10-04. Stage 3: the language model door

What was done:
- Every call to the language model goes through one door (openconsult/llm):
  a table of two jobs, the assessment and the alarm, each with its prompt
  file, answer form, limit on length (1,500 and 1,000 tokens) and limit on
  time (60 s each). One result: an answer, or a failure with its reason:
  too slow, too long, unreachable, bad form, or did not fit. Nothing is
  retried and nothing else is tried.
- The door writes the record of every call itself, table model_call at
  version 2: when, the job, the engine and its version, the model's tag
  and digest, the hash of the prompt sent, exactly what was sent, the raw
  reply, the tokens, the times and the outcome. It lives in the data
  folder only. A version 1 folder comes forward with nothing lost.
- The two prompts cross from v1 word for word as files in
  openconsult/prompts, with their forms and the fixed words around the
  transcript as frames; one loader; the app and the bench read the same
  files. Their hashes equal v1's recorded values and a test pins them.
- One pass (openconsult/consult): the alarm first, then the assessment,
  both with the patient line, the assessment with the earlier names as a
  stale list; the bookkeeping in code; a failed alarm is a third state,
  not judged, never read as no alarm.
- The joint between the door and an engine carries the parts of a call and
  one plain reply. The Ollama engine behind it uses the standard library.
- The app opens the browser by itself once it answers; --no-browser.
- This machine says whether Ollama runs and whether Gemma 4 QAT is
  present, on a machine with a suitable card only.
- The bench kit (openconsult/bench): the case list with checksums, 13
  chains, the replay through the same door, a writer that never writes
  over a result, the scoring with the marks of Tasks 5 and 5b, the word
  check, and the command openconsult-bench. Cases and results live in the
  private log folder; the repo holds the code and the marks only.
- No library added. NOTICE has nothing to add.

The rulings of spec 15.7, each in one line:
1. The stage 2 leftovers are in 15.6. Nothing to do here.
2. The browser opens by itself once the app answers; --no-browser for the
   tests and the GitHub check; no screen is not an error. Done.
3. The same marks: the word check rebuilt 1,898 of 1,898 assessment and
   1,898 of 1,898 alarm calls of arm D exactly, and the 13-chain run met
   every hard mark (7 of 7), both time marks and 8 of 9 soft marks. Done.
4. Gemma 4 QAT only; the joint is built so Claude and Qwen fit later with
   no change to the jobs. Done.
5. The engine bench is stage 3b. The bench takes any engine's address. Nothing else here.

Decided in the plan review of 4 Oct 2026 (Cowork), as decisions of this stage:
- The door sends "truncate": false. Measured that day: by default this
  Ollama (0.33.3) cut a 77,585-token input to 8,195 tokens, half the
  context, and answered as if nothing had happened; with the field it
  refuses with HTTP 400 exceed_context_size_error, which the door records
  as did_not_fit. The word check compares the message, model, think and
  options one by one and then the whole body with that one key removed.
  v1 runs with Ollama's default.
- The record holds the sha256 of the system message as sent, equal to
  v1's recorded value (the file's text less its final line break).
- What crosses the joint is the parts of a call, not Ollama's shape;
  keep_alive 30m lives in the Ollama engine.
- The two This machine lines show only on a machine with a suitable card;
  elsewhere nothing about Ollama is shown and Ollama is not asked.
- The soft marks stand as the numbers fixed against arm N in Task 5b
  (03, 04, 11, 13 at most 1 chain fired; 05 at most 4; script 12 at most
  13 and a median of at most 5 updates; restraint 13, 14, 15 at least 12;
  cleared at least 12 on each emergency script). Arm D's figure is shown
  beside each as v1 today.
- A failed alarm call is a third state in the pass result: not judged,
  with the reason. A script chain with any failed call is a failed chain;
  on 495 and the travel cases a failed pass meets no rule.
- The two time marks were set for a three-call pass; v2's pass is two
  calls (no affect call, which took part in no mark). Reported as written.
- R21's check names no publisher: the prompts hold no guideline word and
  every capitalised word in a prompt is on a known list in the test.
- The sampling override on the door is reachable from the bench only. It
  is not a setting. The engine's address is one fixed value in the store.
- browser.py sits at the top of the package beside cli.py.
- HOME_SO_FAR and the This machine lines are drafts for the owner.

For stages 6 and 12: the door's call waits until the reply comes. The
live consultation must not wait on it in the page's own loop, and a call
already sent cannot be taken back, only its result dropped. Nothing is
built for this now. Stage 6 also ties each model_call row to its
consultation (version 3) and shows a failed call's reason on screen.

Measurements:
- 141 tests, 3.5 s, none skipped (98 test functions; the parametrised
  cases counted as pytest counts them).
- App code about 2,230 lines in openconsult without the bench; the bench
  about 780; the start check 79. Templates and the style sheet 265.
  Tests 2,070 lines. Largest file bench/score.py, 292 lines; largest
  function, its marks table, 64 lines. CLAUDE.md 99 lines.
- The word check, no model: 1,898 of 1,898 assessment and 1,898 of 1,898
  alarm calls of arm D rebuilt exactly (495 and travel from Task 5, the
  13 scripts from Task 5b); Task 5's single-run script calls 242 of 242.
- The run: 16 cases, 13 chains each, 208 chains, 1,898 passes, 3,796
  calls, none failed, no cap hit, no thinking text; 2 h 24 min; the
  card's memory 17,379 to 17,846 MiB. Ollama 0.33.3; Gemma 4 QAT digest
  2dd70431...c4e4, as Tasks 5 and 5b; the two prompt hashes as v1's.
- Marks: hard 7 of 7; time 2 of 2 (495 median pass 4.63 s, slowest
  7.01 s, two calls); soft 8 of 9. The miss is S15 on script 15: 11
  chains of 13 passed the restraint verdict against a mark of 12 (arm N
  and arm D 13). In chains A2 and A3 the assessment at the last update
  gave an empty differential list, so no leader could be judged; the
  alarm fired and cleared in all 13. Task 5b saw four such empty lists
  in arm D, three of them on script 15. The owner and Cowork decide.
- The private word check printed nothing before every commit.
- A1, A2 and A3 gave the same answers throughout on 2 of 16 cases:
  temperature 0 with seed 42 is not reproducible on this machine
  (V1_LESSONS 9.1, seen again).

Made untrue by this stage:
- CLAUDE.md, Running it: the switch and the bench commands added here.
  README: now says the door exists. Both fixed in this commit.
- V2_SPEC.md 15.7, the details: "the model's profile holds ... keep_alive"
  is no longer so (it lives in the Ollama engine); "a request in Ollama's
  shape" nowhere, but the joint is now the plain parts; the two This
  machine lines are on a suitable card only; the record's prompt hash is of
  the text sent. Cowork folds these into the spec at the next brainstorm.
- Spec 15.7 says the assessment's frames and the alarm's frame live in
  the prompts folder as "the fixed words": they are the three .frame.txt files.

Next: the owner's check on port 8001 (the browser opens by itself; This
machine shows the two lines), then push; the GitHub check must be green
on all three systems. Then the stage 3b brainstorm, the engine bench.

## 2026-10-04. Stage 2: the skeleton

What was done:
- The app starts. One person accepts the statement, sees This machine,
  sets up a title, a name and a password, and logs in. The settings page
  has This machine and You. The log page shows the audit log. The reset
  command resets the password. Nothing of a patient, a model or sound.
- One package, openconsult, on Python 3.12 with the lock file committed.
  Libraries: fastapi, uvicorn, jinja2; for tests pytest and httpx2. All
  pure Python or prebuilt wheels; nothing needs a compiler or a card.
- SQLite, from Python's own library. Four tables at version 1:
  schema_version, app_user, audit_log, first_run. Triggers make the audit
  log append-only.
- A GitHub check on Linux, Windows and macOS at every push to v2:
  install from the lock, run the suite, start the app, check it answers,
  stop it. Outside steps pinned: actions/checkout v7.0.1 at
  3d3c42e5aac5ba805825da76410c181273ba90b1; astral-sh/setup-uv v9.0.0 at
  c771a70e6277c0a99b617c7a806ffedaca235ff9; uv 0.12.10.

The rulings of spec 15.6, each in one line:
1. CLAUDE.md now says only documents are limited at the root. Done.
2. CITATION.cff is stage 16. Nothing to do here.
3. Every commit from stage 2 ends with the co-author line. Done.
4. The statement comes first and is audited; no user before it. Done.
5. The 30 minute lock, a named value in logins.py; a consultation holds
   it off through a flag stage 6 will set. Done.
6. The app listens on 127.0.0.1 only, with no flag to change it. Done.
7. The You section: title, name, password, current password first,
   every change audited from what to what. Done.
8. v1's look, the style sheet cut from 195 to about 90 lines. Done.
9. Cloud services with a free trial: later stages. Nothing here.
10. The engine choice: stage 3 brainstorm. Nothing here.

Decided in the plan review of 4 Oct 2026 (Cowork), as decisions of this stage:
- The settings store holds only the data folder and the port; no table,
  no page and no change method until a page-changeable setting exists.
- No page script in stage 2. The refusal helper is server-side Python:
  the page is sent back with the message under the control pressed, and
  the helper raises if the message would land nowhere.
- The wrong-password wait: 1 second after the first wrong try, doubling,
  capped at 5 minutes, cleared by a right password or a restart. A design
  choice, not a measurement; named in logins.py with the review as source.
- A card is suitable when its memory rounds to 24 GB or more.
- After set-up the user goes to the login page.
- The Mac sentence and the card-could-not-be-read sentence are drafts.
- A reset in another process ends the app's logins through a generation
  number on the user row; each login remembers the one it was made under.
- The This machine step is done when its Continue is pressed.
- No test holds its own copy of a sentence. Every sentence is in
  openconsult/words.py; tests take it from there or check which case the
  code chose. The owner corrects wording in that one file.
- The lock clears a screen nobody is using: every page behind the login
  carries a plain refresh instruction to itself with ?quiet after the
  time left. A ?quiet request never counts as use. If another tab kept
  the login alive the page waits again for the time left; otherwise the
  lock line is written then and the page goes to login with the reason.

For stage 6: when a page has text being typed, typing must count as use.
That needs a page script and is that stage's work. The quiet refresh also
re-renders a page, so a page with a form in progress needs the script to
hold the refresh off while typing. The consultation_running flag on
Logins is the hook for the live page.

Three fixes after Cowork's check, same day (stage-prompts/STAGE_02_FIXES.md):
- A page sent back by a form post now names its own GET address for the
  timed move, so a refused Settings form left alone locks to the login
  page and writes the lock line, instead of ending on a 405.
- A wrong current password in Settings is written to the log and counts
  on the same growing wait as the login page; while the wait runs both
  forms refuse and change nothing. The refusal sentence now says the wait.
- No test runs the real nvidia-smi: the command takes the machine like
  its saying and serving functions, and its test gives a made-up one.

Measurements (after the fixes):
- 76 tests, 1.9 s, none skipped. The twins and the parametrised cases
  are counted as pytest counts them.
- App code about 1,350 lines in 20 Python files; largest routes.py, 209 lines.
  Templates and the style sheet, 261 lines. Tests 959 lines.
- Largest function: well under 80 lines. No file near 600.
- The private word check printed nothing before every commit.

Not in the plan: the plan's commits 10 and 11 became one commit, because
the login tests need a set-up user and the only honest way to one is
through the first-run screens. Two drafted sentences were not used:
"Accept the statement first." and "OpenConsult is already set up.",
because a form sent at the wrong step goes back to the right step
instead.

Made untrue by this stage:
- CLAUDE.md, Running it: rewritten here. README: no longer says the app
  does not run. Both are fixed in this commit.
- V2_SPEC.md 15.6 "the settings store ... a change is written to the
  audit log": true from the first page-changeable setting, not in stage 2.
  And "plain pages, with their scripts in their own files": there are no
  scripts yet. Cowork folds both into the spec at the next brainstorm.

Next: the owner's check on port 8001, then push; the GitHub check must be
green on all three systems. Then the stage 3 brainstorm.

## 2026-10-04. Stage 1: the v2 branch is opened

What was done:
- A new branch, v2, in its own folder. It shares no history with main.
- Three commits: the spec and the lessons; the licence, the notice and the
  ignore list; CLAUDE.md, this file, a holding README and the stage prompt.
- No code. Nothing runs yet.

Decided by the owner on 4 Oct 2026 (spec 15.5):
- The spec is approved. It changes only by a dated ruling of his.
- A privacy pass before anything is public. Nothing committed names a
  family member, a colleague, a home or a place.
- One spec, and it lives in this folder.
- The licence stays as v1: AGPL-3.0-or-later.

Waiting for later stages:
- The community files (CONTRIBUTING, SECURITY, the code of conduct,
  CITATION.cff, the issue templates) cross from v1 in stage 16, before the
  join of spec 14.3.
- NOTICE gains an entry in the same commit as each third-party component.

Made untrue by this stage: nothing.

Next: stage 2, the skeleton, after its brainstorm.
