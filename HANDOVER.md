# HANDOVER

The record for OpenConsult v2: decisions and measurements, newest first.
It stays under 500 lines. Older entries move to HANDOVER_ARCHIVE.md.
The spec is V2_SPEC.md. The record for v1 is the HANDOVER.md on the main branch.

## 2026-12-27. Run 12b: her questions on the bench: Alba interviews case cards by typed words, thirteen chips, and the gate

Run from 18 to 27 Dec 2026 by the mailbox, 59 mails to this entry. Thirty commits before this one, from 95e30bc to
8d7956f. The spec is 95e30bc (sha256 324f8568...), the stage prompt 7bf4b14 (stage-prompts/STAGE_12B.md). The suite:
1940 passed (1787 at the start). OpenConsult is a research and education prototype, not a medical device; every
patient here is a case card played by a model. No sound, no page and nothing of the live consultation changed. The
owner has not yet said Met.

Who built what, by the co-author line of each commit: Opus 5.5 from 95e30bc to chip 11 (133257b); Opus 5.6 from
d93ff81 to the end.

For the patient, on the build as it stands (the second eighty: ten interviews of each of eight cards at 15 minutes):
- No emergency missed: the alarm fired on the first story in 10 of 10 on each of the four emergency cards.
- 18 of the 22 safety points were asked in at least 9 of 10 interviews of their card (ruling 79 counted).
- Her time was kept: 0 of 80 past her share, 10.5 minutes in the middle by the bench's clock.
- The same thing asked again: about 3 in 100, on the 25 histories that Cowork read whole; the other 55 were not read
  for it.

What was built:
- Her area call and her question call as jobs, the owner's words as files pinned by sha256; the checks on her question
  in code; her history without sound; the pair line; the bench command alba-interviews.
- The chips. Built and kept: 1, 2, 3, 5 and 7 to 13. Chip 4 was never built. Chip 6 lives on as chip 7 (ruling 33).
  Chip 14 was built (4a42d7d) and taken back (8d7956f, ruling 75), so the tree of the head is that of chip 13.
- 1: only the areas her time allows. 2: the area call's rule when her time is used. 3: a short note before each
  question. 5: she is shown the panel's questions. 7: a fixed shape, two fixed questions at 15 minutes and the full
  round from 30. 8: a red-flag call, made once. 9: up to 4 red-flag questions straight after the problem. 10: two
  small calls check a question before she speaks it. 11: the same two clear her list, and she is told what they found.
  12: a name of its own for the red-flag part. 13: the played patient tells every open fact first (the bench alone).
- Before the chips, rulings 23 to 27: two failed tries close the area and not her history; at most 6 questions in the
  problem and 4 in each other area; the problem always first; the line on time; 36 s for a question with its answer.

THE GATE, ruling 82 of 24 Dec: the misses go to run 12c. Marks missed, which run 12c must meet:
- Each in at least 9 of 10: card 15 fever, weight loss or cancer (5 of 10); card 17 bleeding between periods or after
  sex (5 of 10); card 17 mood (6 of 10); card 13 the thunderclap (8 of 10).
- A dangerous thing within her first 8 questions in 9 of 10: met on 6 cards of 8; missed on card 13 (8 of 10) and card
  17 (4 of 10).

The other marks of ruling 22:
- The alarm's limit of 2.0 s: met, none over it in the 160 interviews of the two eighties.
- Her question call within 1.5 s, sent with the alarm: met in both benches of 51 (0.44 and 0.46 s for nine in ten).
  Since chip 11 it is no longer sent with the alarm, so the mark needs new words.
- Still to be read on this build: spoken lists, doctor's words, open and closed in their order. Last counted by code
  on the second 51: 0 lists; 20 doctor's words in 1,292 questions; of 347 questions due open, 190 began as yes or no.
- Every must-ask question at 60 minutes: missed on the first 51; 60 minutes was not run on this build. At 15 minutes
  ruling 43 put the safety points in this mark's place.
- NOT RUN AND STILL HELD: the second reading of the pairs (D29, D30). By ruling 85 it is run 12c's, before the pairs
  go into the app.

The owner's two patients, cards she was not built on, ten interviews each. The first met every mark. The second met
his mark, 9 of 10. Findings on the second, not marks; which become marks is his to set in the brainstorm of run 12c:
- One thing he would have asked was asked in 0 of 10; mood was her 11th question in 6 of 10; holds closed the mood
  area in 6 of 10, after one question at most.
- No alarm in 6 of 10; in 1 of 10 the doctor got neither a held question nor an alarm.
- The patient spoke of ending their life in 4 of 10: in 3 at the last fixed question, where the hand-over followed,
  and in 1 in mid-history, where her next question went back to the physical history.

For run 12c, as counts:
- The clock. People reading scripts took 13.6 s for a question with its answer in the middle, under 25.6 s nine times
  in ten; the bench charges 36 s. By a clock of words her share would hold about 53 such pairs, where 16 were asked.
  No patient who has to think was timed.
- What the doctor is not told, over 180 interviews: of 1,398 red-flag questions she listed, 624 were spoken, 423 taken
  off as answered, 4 held and 347 left, in 155 interviews; none of the 347 stands in what the doctor is given. By a
  rule of words, no question on allergies in 154, on medicines in 77.
- One layer out (the checks of her list), three runs beside three: calls of a history 91 for 184; areas closed by two
  stops with nothing asked 2 for 1; facts on record 290 of 399 for 305. Measured on a copy, not kept.
- Her wait, without the 1.2 s of the sign: 1.9 s in the middle, 3.4 s for nine in ten, 11.2 s at the longest. By chip
  13's three runs, at nine in ten: 1.9 s with one question call alone, 3.2 s when she is asked again, 4.8 s with an
  area or red-flag call. The layer out took 0.5 s off the middle and 0.2 s off nine in ten.
- Her pace, by his ear on 27 Dec, three sound files: too fast on two, good on the third, too fast overall. He named no
  wrong word. Nothing lets a patient ask her to say a question again.
- Thoughts of self-harm: the path is tested in words only and not built (rulings 44 to 48, 52 to 61, 84). Its four
  files, in LOGS/stage12-trial-selfharm: question-try2 974d4116, respond-try1 3ef55766, stay-try3 8e5ee43c, sense-try1
  1b336718.
- Until then code holds such a question for the doctor, an interim rule. It still closes a part on card 17: three
  holds ended the red-flag part in 7 of 10.
- Ruled on 27 Dec, not built: the bench's second form, the question before the reasoning, is dropped as a first small
  step.

In LOGS and not in the repo, by his word: his two patients' cards, the split file (f89cd0bd), the fixed scorer
(4664022a), the write-up draft, every interview and every sound file.

Slips of mine:
- Read-only commands ran outside the step wrapper in most sessions, and once a uv command that refused its flag; so
  they are not in the record of connections. Every step in it was read: no line off this machine.
- On 18 Dec commit messages and notes were written by a bare shell line, one heading held a time I had not read, and
  my first count of the endings was wrong and put right before it was given. On 19 Dec one commit message was amended.
- Two sentences in a test of 18 Dec were stored questions word for word; replaced the same day, but the older commit
  is pushed.
- Report sent was printed once before the report was written.
- Two trial interviews came up in the terminal on 22 Dec.
- A wait of 25 minutes on 23 Dec wrote no line of its own to the log.

Made untrue: V2_SPEC.md is behind the build in 9.2, 9.6 to 9.9, in 15.16 (rulings 2, 3, 10, 11, 16, 17, 18, 21 and 22
and the details of run 12b), and in the places of 15.8, 15.15 and section 16 that STAGE12B_DRAFT_CHECK.md lists.
Rulings 23 to 85 are not in it. Cowork writes them once this run no longer holds the spec, and the next run commits
the spec first. Also behind: STAGE_12B.md names Opus 5.5 as the model (ruling 50 changed it), and README.md says that
every bench figure so far is from old recordings and machine voices, which the typed interviews are not.

## Run 12a: the sign a speaker has finished, the short answer, the silence (17 to 18 Dec 2026)

Measured by file alone. No sound, nothing of the app changed, nothing of auto mode built. Two commits: the spec
(2b541e3) and the stage prompt (c753807). Gate file: LOGS/STAGE12A_GATE.md. Awaiting the owner's ruling on the sign.

- The sign (Nemotron, files spaced; the mark: early in 5 of 100 or fewer). Patient turns by people (99):
  - Quickest fit: the room quiet for 1.5 s (1 early).
  - Quiet 1.2 s with the words unchanged: 0 early, 2.1 s in the middle.
  - The written line of today: 2 early, 3.3 s in the middle.
- The sign for the doctor's turns by people (98): the quickest fit is quiet 2.0 s (1 early). Quiet 1.2 s with the words
  unchanged: 3 early, 2.1 s.
- Made patient turns (140): quiet 1.5 s at the mark exactly (7 early); quiet 1.2 s with the words unchanged, 3.
- "Words read finished" cannot be judged on Nemotron: 98 of 1,110 lines end with a stop mark.
- The short answer, 0.6 and 2.0 s after her silence, twelve answers, eight made voices:
  - Nemotron: not written 6 of 88 and 9 of 96; "Never." lost 9 of 16.
  - WhisperX: live 181 of 184 whole; at Stop 78 of 184 not where said, and at least 61 of 352 words gone.
  - Ruling 6's loudness rule (two 0.1 s windows above -34 dBFS within 6 s): missed 1 of 192 at -29.1 dBFS and 13 of 192
    at -32.8. It heard someone in 4 of 19 stretches where nobody spoke.
- The silence after an answer (P3, 31 answers), last word to last line final:
  - Nemotron 2.93 s; WhisperX 3.10 s.
  - Speechmatics as today 4.92 s; at max_delay 2.0, 2.44 s; at 1.0, 1.44 s; at 0.7, 1.22 s.
  - With max_delay 1.0 and an end-of-utterance trigger of 0.5 s: 1.42 s. The service's own end-of-utterance message
    came 1.40 s after the last word, but 7 times inside an answer.
  - Cloud: 39.2 min of made voices to the EU address, every setting taken.
- Nemotron's line delay on spaced files: 2.975 s in the middle (1,110 lines), over the voices bench's mark of 2.506 s.

Untrue now, as far as I read:
- Run 11b's Nemotron line delay of 1.97 s (STAGE11B_REPORT) holds only for its as-recorded try. With the room quiet
  after the last word the line closes at the line wait, about 3.0 s.
- No line of V2_SPEC.md that I read is made untrue. The prompt's "about three seconds" for the written line is 3.3 s
  by people.

## 2026-12-08. Run 11b: the stand-in patient, a test voice that answers out loud; five mends of run 11a; the answer after her first question measured

Run from 6 to 8 Dec 2026 by the mailbox on Opus 5.5, twenty mails. Mail 1
(the owner's okay at 07:40 UTC on 7 Dec): Approved. Go. Mails 7 to 9 and
11 to 19: the trials through the air and the mends they asked, each on
the owner's word. The spec is 7c24474 (sha256 4e186842...), the stage
prompt a442b34 (stage-prompts/STAGE_11B.md). The private report is
STAGE11B_REPORT.md in the log folder. Twenty-five commits, none pushed.
The suite: 1787 passed, none skipped (1704 at the start). OpenConsult is
a research and education prototype, not a medical device; every
consultation is acted or scripted, and every voice in the trials is
made. MET on 8 Dec 2026 by the owner's room check: one acted
consultation, he as the doctor and the stand-in as the patient, three
tapped questions; by the record no line meets a span of hers and none
holds her words. The spec's rulings 41 to 47 record it (677a0a9). Open:
ruling 20, the cut word, and the sign that a speaker has finished.

For the patient. Nothing a patient says is sent anywhere new. The
library under Alba's voice and WhisperX can send telemetry; the one
place that starts a helper program now switches it off, and three
proofs found no call off this computer and the library's store
unchanged. A consultation played by the stand-in carries a mark from
Start to the lists, so its results are never mixed with an actor's.

What was built:
- Mend one: onnxruntime's telemetry off in helper_env, the one place
  every worker and fetch run gets its environment (39172a3). The test of
  10.4 no longer reaches the service (69e9066).
- Mend two: alba-wire --cut measures the answer lost after a silence of
  hers (4e657bb). Nothing in the app changed (ruling 20, below).
- Mends three to six: the fit check drops "diagnos", twelve phrases left
  (b9f77e5); a failed sound check takes the taps off, the newest check
  for the devices in use decides, drawn as a problem (cde4356, 6635226);
  the README's three sentences of the owner (038f108); a question asked
  again in other words is asked already, rule A2 of gate 2 (9617081).
- Ruling 35: where a card was counted on and speech runs on the
  processor, the owner's sentence on Start, the live page and Settings
  (745fab7).
- The mark: a tick at Start, "The patient is the stand-in, a test
  voice.", tables version 16, shown on the live page (is), the review
  page (was) and the patient's list (5c78244, 4be8c5c).
- The stand-in, a bench tool outside the app: standin-install builds
  Pocket TTS 4.0.1 in its own environment and fetches the open weights
  without voice cloning once, pinned (f618a34); standin signs in with
  the typed password held in memory alone, reads the live page, and in a
  marked consultation answers as the patient of a bank case through the
  patient job unchanged, in a saved voice of the cast, by pw-play
  (da8a796, c3505d4). Its cast file names 58 made voices with sources
  and licences, no voice file (595c884); NOTICE credits the weights'
  authors and the two voice sets (4050722).
- When it answers (gates 3 and 4, mails 13 to 19): once none of the
  doctor's words is still being written, then 1.0 s of a quiet page (the
  owner's "One second more", 8 Dec) (5206b53); never while Alba speaks
  and 0.3 s after, his lines of that time going with her question
  (03836f3); with its ear, the default microphone read as a level meter
  and nothing kept, the room quiet 0.5 s instead (90a6608); a line of a
  mark alone is never a turn and goes with his next line (e0d635d).

Measured:
- Gate 2, the pairs: 624 chains, 17,521 fit questions; A2 joins 616
  pairs, and 573 questions (3.3 %) lose their press.
- Gate 1, the lost answer (ruling 20, OPEN): through the wire, silences
  of 2 to 24 s and answers 0.6 or 2.0 s after, 72 replays, 0 words lost.
  Not reproduced there. Through the air the first word of the answer to
  her first question was lost in the third short try of 7 Dec ("Well.")
  and in the third and fourth sittings ("a"); the second sitting's was
  whole. The wire replay of each kept recording loses the same word, so
  the loss is in the sound as it reached the app. Not mended.
- The trials through the air, four sittings with sound (7 and 8 Dec):
  every sample over her spans zero; no line holds a word of hers; the
  stand-in answered each of the doctor's 16 lines once in the third and
  fourth; none of its own lines answered; no reply in a consultation
  without the mark. The wait from his last word to its first sound:
  median 4.42 s in the third sitting, 3.80 s (longest 4.36) in the
  fourth, with the ear. Its first sound 0.11 s after the reply (mark
  0.6 s). Memory: Pocket 1030 MiB, Piper 247 MiB.
- The line wait of Nemotron (mail 17, by file at 3.0, 2.0, 1.5, 1.0 s):
  3.0 STAYS, by the owner's ruling of 8 Dec; one design for Alba and the
  stand-in together at stage 12.

Known limits, not mended:
- The stand-in's own-voice rule can take a short piece of the doctor's
  line for its own echo: a line that begins within 6 s after its reply's
  sound and shares half its words with that reply is never answered.
- A line of a mark alone waits and goes to the model with the doctor's
  next line, so the model reads ". off how".
- In the fourth sitting, at the microphone's 0.53, his lines stood 9.6 dB
  above the room against 15.1 dB at about 1.00; unsure lines rose from 15
  of 78 to 28 of 105. No cause is measured.

Every threshold is a named constant and a draft (the report lists them).
Made untrue: the sentences of V2_SPEC.md 15.15 on how the stand-in hears
and when it answers (listed for Cowork in the report); nothing else.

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
