# HANDOVER

The record for OpenConsult v2: decisions and measurements, newest first.
It stays under 500 lines. Older entries move to HANDOVER_ARCHIVE.md.
The spec is V2_SPEC.md. The record for v1 is the HANDOVER.md on the main branch.

## 2026-12-01. Run 11a: Alba's voice in the app: the tapped question, the silence that keeps her out of every sound the app keeps, Stop Alba, and the sound check

Run on 1 Dec 2026 by the mailbox, the first run on Opus 5.5. Mail 1
(the owner's okay at 10:28 UTC): Approved. Go., with the review of the
plan, which won over the plan. Mail 2 (13:00 UTC): the proof through
the air, and four points more. Mails 3 and 4 (13:24 and 14:44 UTC): a
trial of a softer edge, and its change if the trial earned it. Mail 6
(17:29 UTC): the owner's choice, take that change out again. Mail 7
(18:45 UTC): the proof through the air run a second time. Mail 8
(22:08 UTC): the owner's room check found one fault of the review
page, mended (below). The
spec is 0fdc460 (sha256
b908480e...), the stage prompt a16085e (stage-prompts/STAGE_11A.md).
The private report is STAGE11A_REPORT.md in the log folder. Twenty-three
commits: the build, mail 3's change (56f0429), its revert (dcaae28),
the room check's mend (487a481) and the entries', none pushed. The
suite: 1704
passed, none skipped (1589 at the start); each commit's suite ran on
exactly its own tree. OpenConsult is a research and education
prototype, not a medical device; every consultation is acted or
scripted. The owner's room check: one acted consultation, seven taps
(six asked to the end, one stopped); by the record no line meets a
span, the note cites none of hers, the recording is silent over all
seven spans, and the telling went out letter for letter. AWAITING THE
OWNER'S LOOK at the same consultation on the mended review page.

For the patient. A computer voice asks a question only when the doctor
taps it, one at a time, and the first time says, letter for letter:
Hello. I am Alba, a computer voice. Your doctor has asked me to ask you
a question. She is told again if that sentence was cut. While she
speaks and for her tail after, the microphone's sound is silence at the
one place it enters (Consultation.sound), before the recording, the
loudness and the transcriber; so none of her words is ever a line, and
the note cites only lines. What a patient says over her is lost, by
design; the review page shows where.

What was built:
- Piper 1.8.0 as a program of its own, in its own environment from its
  own lock file (openconsult/alba/piper), and openconsult install-voice:
  the environment, then en_GB-alba-medium of the makers' store at
  revision a2a2ad27..., fetched once with no token and pinned by sha256
  (63,221,984 bytes). Licences in NOTICE. The app's project gains no
  package. Her sentence of ruling 12 is 6.4 s of sound, made in 0.1 s.
- Tables version 15: alba_said (each part of her sound: words, span,
  times, how it ended, where cut, told, the voice's stamp), alba_check,
  consultation.alba_voice. Her rows go with their consultation.
- The silence (alba/silence.py), counted in the microphone's samples:
  from the hand-over to the page's word (ended, stopped, failed) or the
  page going or Stop, then the tail; by itself after the sound, an
  allowance of 2.0 s and the tail. Tail floor 0.3 s, ceiling 1.5 s.
- The tap: the page names a pass and a place, never words; the server
  speaks only what passes v1's check carried as rules (a) to (d) with 13
  phrases (alba/fit.py); every refusal audited with no word of the
  question. The page begins her sound within 1.5 s or not at all, and
  stops it by its own timer. Stop Alba while she speaks. A question
  asked to its end shows Asked; one cut short stays offered.
- Her words on the live page, the review page (both views) and the
  player, at their place by time, in a look of their own, never a line;
  a part that did not play to its end is marked so.
- Settings, Alba: her voice on or off (saves by itself, holds from the
  next consultation), installed or the command, and the sound check:
  she says the owner's sentence of ruling 13; the room, whether heard,
  the delay and the tail are measured; the doctor answers Did you hear
  Alba clearly? A tap acts only under a passed check for the speaker and
  microphone in use; each tap that cannot act says why.
- The bench: alba-wire, alba-wire-score and alba-fit (the
  bench-commands skill).

Measured:
- Proof one, in the suite: every sample over a span and its tail zero.
- Proof two, s14 through Nemotron and WhisperX, 11 fixed spans, tails
  0.3 s and 1.5 s: every sample over a span zero, no more number words
  than without her, and no number word in a span, in all four arms (at
  Stop a word goes by its own time where the choice gives one; by the
  whole line, one arm counted the patient's own "one" in a 60 s line).
  MISSED, and accepted by the owner for this run: the patient's words
  outside spans and tails lost, at most 2 %: 3.4 % and 4.9 % on
  Nemotron, 2.2 % and 4.2 % on WhisperX, at tails of 0.3 s and 1.5 s;
  20 of the 25 within 2 s after a silence ends. The first word or two
  after a silence can be lost when a person is already talking as it
  ends. A softer edge is for stage 12.
- A softer edge, tried and taken out. Mail 3's trial on that bench at
  tail 0.3 s, words lost outside summed over both choices: as built
  10, 10, 10; a fade-in after the tail of 30 ms 15, of 100 ms 10; a
  steady hush (-43 dBFS) to the transcriber alone over her span 13;
  hush and fade 100 ms 9, kept by the rule set before it (56f0429).
  Found after: her counting voice is made afresh each run and its
  length varies, so the silence ended 0.25 s later in some runs;
  matched on that, no gain. Proof two again on 56f0429 lost more than
  as built: 13 against 10 at 0.3 s, 18 against 15 at 1.5 s, every
  mark of R6 passing. Under the hush WhisperX wrote three lines "Thank
  you." no one said on the live page at the start of her spans (one
  with zeros); none at Stop. The owner chose to take it out; dcaae28
  reverts it, and nothing of it stays in the app or the bench.
  For a later trial on this bench: make her voice once and keep it for
  every run, or match runs by where the silence ends; and add a mark
  that counts made lines, those holding no word of the script, not
  only words against the replay without her.
- Proof three, through the air, on the machine's speaker and
  microphone, at bfef11a (the code as it stands again), 30 taps on
  Nemotron, no one speaking: the check passed
  (delay 0.19 s); every sample over the 30 spans zero beyond 1 ms of
  an edge (144 at edges, all the 16 samples after the silence's
  stored end, rounded to the millisecond); no line at all, so no
  number word. MISSED on 2 of 30: the room within 3 dB of its level in
  the 0.5 s after each tail (+4.0 and +9.4 dB). Both rise late rather
  than decay; the room's noise explains one by every figure, and most
  likely the other, not proven. A second run, at e66f202 (the app as
  at bfef11a), the same speaker and microphone: the check passed
  (delay 0.19 s); no line at all, and no line began inside a span or
  within 1 s before one; every sample over the 30 spans zero beyond
  1 ms of an edge (176 at edges, all at the stored end); the room mark
  MISSED on 2 of 30 again, on two other spans (+6.1 and +9.4 dB), while
  the two of the first run passed. Neither stretch has her pitch or
  matches her last word, and one runs on into the room's own time; the
  room explains both by every figure. No span failed twice.
- The count fit to speak on the three stage-3 benches: 94 %, 93 % and
  99 % of distinct questions fit; "diagnos" refuses history questions.

Found in the browser walk and mended: a tap lost when a pass redrew its
button between press and release; Stop Alba gone when a pass landed
while she spoke; a failed or cut question shown as asked.

Found in the owner's room check and mended (487a481): on the review
page a run of lines by one speaker was one block, with her parts after
it, so one person's answers to several questions ran together and none
could be told to its question. Now a turn is broken where a part of
hers falls inside it (alba/pages.py, broken): lines before her above,
lines after her below as a block of their own with its own line range
and press; both views. No line, number or word changes; with no part
of hers the page is the same byte for byte. The live page draws each
line apart and already placed her by time: not changed.
NOT MENDED, for the next run to measure and mend: after the first span
(the telling, so about 12 s of silence) Nemotron wrote nothing for
about 5.5 s, though the answer began 0.6 s after the silence ended and
stands in the recording; after spans of about 4 s the answers were
written. One consultation: likely, not measured.

Every threshold is a named constant and a draft for the owner (the
report lists them). Made untrue: the README's line "Alba and the
teaching mode come later." (not changed here; the owner's). Older than
this run and not touched: two pages of one live consultation both
record into one recording.

## 2026-11-25. Run 10b: the pages of teaching mode, typed: a learner works through a case from the patient's first words to the feedback

Run on 25 Nov 2026 by the mailbox. Mail 1 (the owner's okay at 07:51
UTC): Approved. Go., the plan with nine points. The spec is 9e5ab33
(sha256 f744710e...), the stage prompt 4d4e399
(stage-prompts/STAGE_10B.md). The private report is STAGE10B_REPORT.md
in the log folder. Twenty commits of the build and this entry's, none
pushed. The suite: 1585 passed in about 165 s, none skipped (1477 at
the start); each commit's suite ran on exactly its own tree.
OpenConsult is a research and education prototype, not a medical
device; every scenario is made up. AWAITING THE OWNER'S ROOM CHECK: one
case of the bank, typed, in one sitting.

For the learner. A learner who is taught something wrong is harmed
(12.3). So no page shows a sentence a model wrote as if it were fact:
- A tab Teaching, after New patient. Its page says that OpenConsult is
  not affiliated with or endorsed by the RCGP, and not to type a real
  patient's details. Then a new case (26 topics, Surprise me, three
  levels), the eight cases of the bank, and your cases.
- A case: the patient is presented by name, age, sex and opening
  words. The learner types; the actor answers from the patient's side
  of the scenario alone; each line stands as typed with the learner's
  own number, 1, 2, 3. End the history: one press, no way back.
- The examination: the scenario's own findings for what was asked, and
  the owner's sentence, The case gives no finding for this., where the
  case holds none. Finish the examination shows the rest (D10).
- The owner's three questions, one at a time; they go to no model.
- The feedback, in the order of 12.4, built by code from the model's
  numbers after the rule of teaching/shown.py: every word of a point
  is the scenario's, every quoted line the learner's. No grade, no
  count (D5).
- THE KNOWN FAULT ON THE PAGE (15.14, ruling 20): on Gemma the
  feedback credits a red flag that was not asked about in about one
  feedback in five. The page cannot cure that. One line above the
  marking points tells the learner to check each Met against their
  own line beside it; a point met with no line left says: No line of
  yours is quoted for this point. Check it yourself. What the model's
  answer left out is shown as Not judged, never as not met.
- After the feedback: Show the whole scenario, and Flag this case as
  wrong. Before the feedback nothing of the examiner's side, and
  nothing unsaid of the patient's, is in any page, script or address:
  a test reads every byte served for a made case at each step.

What stands in the repo.
- Version 14 of the tables: five tables of teaching's own
  (teaching_case, _turn, _examined, _call, _flag). A case holds its
  scenario as it stood at the start; teaching_call ties a row of the
  shared record of model calls to its case. A delete removes a case
  with every row and every stored call of it in one transaction; a
  flag stays, with its own copy of the scenario.
- The bank: nine files of Cowork's in openconsult/teaching/bank, byte
  for byte, pinned by sha256. The file's name and id name the
  diagnosis and never leave bank.py: a case is Case 1 to Case 8.
- openconsult/teaching: bank, cases (the rows), play (the steps and
  the calls), feedback, scenario, checks, room, words. One module of
  pages, web/teaching.py. Teaching's sentences are in
  teaching/words.py, not in words.py.
- NO WORD A MODEL READS CHANGED: the prompts folder is file for file
  what it was at 69135bb. Every request is built by teaching/frames.py.
- The cloud statement holds the owner's line for teaching, last in
  What is sent whenever Claude is the model; a tick given before it
  stood is asked for once more. The mark Cloud stands on the teaching
  page and on a case until its feedback is made, with What you type
  goes to Claude. and the cost. No case starts in cloud mode without
  the tick, or where no model can be reached (R15; 10.4).
- A fresh scenario is shown only when the door held it to the form
  and code finds no dose in the plan (one function for the app and the
  bench, teaching/checks.py) and nothing missing.
- HOW LONG A HISTORY MAY GROW (teaching/room.py), counted from the
  stored calls of run 10a: the feedback's request stays within the
  window on every engine at 33,000 characters, about 130 lines of mean
  length on the longest scenario. The page says so before and refuses
  a line at the bound. NOT MEASURED: a feedback on a history longer
  than the bench's longest, about 21 lines.
- Settings, Teaching: the default level, which saves by itself, and
  the flagged cases. Five audit lines of teaching, counts only.
- The slow Windows tests: tests/made_up_run.py writes the rows of a
  made-up run in one transaction (12 commits where there were 704);
  the rows are byte for byte the same. The proof is GitHub's Windows
  after the push.

Measured. THE ONE CASE ON THE LOCAL MODEL, through the pages, on vLLM
0.31.0 (the owner's word of 07:51): Case 2, 17 lines, 6 examination
requests, the feedback; 24 stored calls, none failed. By code: 24 of
24 requests hold their prompt file letter for letter and exactly what
frames builds; 17 of 17 requests of the patient hold no entry of the
examiner's side. A reply typically 0.20 s, slowest 0.79; the feedback
2.83 s. The feedback credited 14 of 14 points, 8 with a line of the
learner's and 6 with none quoted. No reply was judged. NO TEACHING
CASE HAS YET BEEN PLAYED ON CLAUDE THROUGH THE PAGES: cloud mode is
built and tested against a made service; nothing left this computer.

Seen in a real browser (this machine's Chrome, cut off, a profile that
had seen 69135bb; it ran the built scripts): every page; a case at 3
lines and at 130; a second press; a failed reply; a load, an ended
login and a stale page with typed words kept; scripts off; 420 px. Two
faults found there, each mended in a commit of its own: the box moved
down the window at each send; with no script the box lost the cursor.

Older tests restated, old and new in each: three that read the
statement's lines or sentences; the test of version 12 (13 to 14); run
10a's test of no table and no route; and one the plan did not name,
the list of the forms of Settings that save by themselves.

Flags for the owner, each in the report. A SLIP OF MINE BROKE A RULE:
one private check script built the app outside the suite's guard and
asked the system's secure store (6 connections to the session bus);
nothing was printed, sent or written; mended before it ran again.
Drafts he meets on screen: every sentence of teaching but his six.
Not ruled: which model is offered for which job. The perimenopause
case (Case 7) still holds no examination finding. words.py (1,341
lines) and schema.py (727) are over their targets.

Made untrue, and not mine to change: the README says that the
teaching mode comes later (the details: it waits for the owner's
ruling on which model is offered). The spec's details of 10b say the
default level is saved by a press (ruling 47 won, by mail 1), put the
mark on every teaching page (it is not on a finished case), and do not
hold the third check of a fresh scenario or The case in short. No help
page exists.

Mail 2 (the owner's room check of 25 Nov, his okay at 12:47 UTC): two faults of a page mended. 51b9437: a page that waited for its feedback asked again at an address with a # part, so the browser loaded nothing and the feedback never showed by itself (brought in by fd73468). f38df71: after Delete the question was out of sight at the page's top. Suite 1589; STAGE10B_REPORT_2.md.

Next: the owner's room check of run 10b, one sitting.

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
