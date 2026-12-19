"""The table of jobs (spec 15.7; V1_LESSONS 3.11). Each job names its
prompt file, its answer form, the frames around the transcript, its
limit on length, its limit on time, and what happens when it fails.
Stage 3 filled two; stage 6a added the label check (15.9 ruling 17;
15.10 ruling 7); stage 6b adds the note (15.10 rulings 3, 5 and 8);
step 6c the drug-name call; run 10a the four of teaching (15.14); run
12b Alba's area call and question call (15.16); the others of spec 10.2
arrive with their stages."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Job:
    name: str
    prompt: str          # the prompt file's name in the prompts folder
    form: str            # the answer form's name
    frames: tuple[str, ...]
    max_tokens: int
    timeout_s: float
    on_failure: str


# The note's limits are the bench's figures, which the bench reads from
# here (spec 5.1): the longest note of the rehearsal of 11 Oct was 1,284
# tokens, so 3,000 is more than twice it; the longest call was 8.2 s.
NOTE_MAX_TOKENS, NOTE_TIMEOUT_S = 3000, 120.0

# The limits are v1's after consultation 486 for the assessment (1,500
# tokens, 60 s) and the alarm's cap (1,000). The alarm's 60 s is a design
# choice: v1 left it at a default nobody chose (spec 15.7).
JOBS = {
    "alarm": Job(
        name="alarm", prompt="alarm", form="alarm", frames=("alarm",),
        max_tokens=1000, timeout_s=60.0,
        on_failure="The pass keeps the earlier alarm state and says this pass's alarm was "
                   "not judged; the assessment still runs.",
    ),
    "assessment": Job(
        name="assessment", prompt="assessment", form="assessment",
        frames=("assessment.first", "assessment.later"),
        max_tokens=1500, timeout_s=60.0,
        on_failure="The alarm's result stands; the earlier differential names stay the stale "
                   "list for the next pass.",
    ),
    # The limits are the bench's named figures (15.9, the details of part
    # two): the longest page of the rehearsal had 124 lines and a line of
    # the reply is about 13 tokens.
    "label_check": Job(
        name="label_check", prompt="label_check", form="label_check", frames=("label_check",),
        max_tokens=3000, timeout_s=120.0,
        on_failure="The labels stand as they were; the review page says at the control that the check "
                   "did not run and why, and offers it again. Nothing is asked a second time by itself.",
    ),
    # The drug-name call at Stop (15.9 rulings 18 and 39; 15.10 rulings 20 and 21). The bench's longest
    # reply was 1,237 tokens of its 1,500 on a page of nine minutes, so a longer page would pass 1,500:
    # 3,000, and the bench's 90 s (its slowest call 6.6 s). The bench reads both from here (spec 5.1).
    "drug_name": Job(
        name="drug_name", prompt="drug_name", form="drug_name", frames=("drug_name",),
        max_tokens=3000, timeout_s=90.0,
        on_failure="The review page says the check of drug names did not run and why, and that no drug name is marked. "
                   "Nothing is asked a second time, and no control asks again.",
    ),
    # The two calls of 8a (15.12, rulings 2, 3 and 8; R30). Design choices
    # until the bench measures them: the list's reply is a reasoning under
    # 60 words and a few items, so 1,500 tokens and the assessment's 60 s;
    # the letter's a reasoning under 80 words and four paragraphs, about
    # 700 tokens, so 2,500 and the note's 120 s.
    "referrals": Job(
        name="referrals", prompt="referrals", form="referrals", frames=("referrals",),
        max_tokens=1500, timeout_s=60.0,
        on_failure="The review page says the referral list could not be made and why, and offers to make it again; "
                   "name a specialty still drafts a letter.",
    ),
    "letter": Job(
        name="letter", prompt="letter", form="letter", frames=("letter",),
        max_tokens=2500, timeout_s=120.0,
        on_failure="The letter's page says the letter could not be drafted and why; Draft again is offered. "
                   "Nothing is asked a second time by itself.",
    ),
    # The guideline summary of 8b (15.12, rulings 6 and 7; R30): a covered
    # summary is under 150 words, about 250 tokens, so 1,000; the pass
    # calls' 60 s. Design choices until the bench measures them.
    "guideline": Job(
        name="guideline", prompt="guideline", form="guideline", frames=("guideline", "guideline.passage"),
        max_tokens=1000, timeout_s=60.0,
        on_failure="The panel says the summary could not be made and why; the pass and the alarm are untouched; "
                   "the next change of the top two differentials asks again.",
    ),
    # The four jobs of teaching (15.14, rulings 10 to 13 and the details of run 10a; R30). The limits are design
    # choices until the bench of run 10a has measured them; the sentences are drafts, and no page shows them before 10b.
    "teaching_case": Job(
        name="teaching_case", prompt="teaching_case", form="teaching_case", frames=("teaching_case",),
        max_tokens=4000, timeout_s=180.0,
        on_failure="The page says that the case could not be written and why, and offers to write it again; no patient "
                   "appears. Nothing is asked a second time by itself.",
    ),
    "teaching_patient": Job(
        name="teaching_patient", prompt="teaching_patient", form="teaching_patient", frames=("teaching_patient",),
        max_tokens=300, timeout_s=30.0,
        on_failure="The page says that the patient's reply did not come and why; what the learner typed stays in its box "
                   "and can be sent again. No reply is made up.",
    ),
    "teaching_examination": Job(
        name="teaching_examination", prompt="teaching_examination", form="teaching_examination", frames=("teaching_examination",),
        max_tokens=300, timeout_s=30.0,
        on_failure="The page says that the examination could not be read and why, and the learner can send it again; no "
                   "finding is shown for it, and never the sentence that nothing abnormal was found.",
    ),
    "teaching_feedback": Job(
        name="teaching_feedback", prompt="teaching_feedback", form="teaching_feedback", frames=("teaching_feedback",),
        max_tokens=2500, timeout_s=120.0,
        on_failure="The page says that the feedback could not be made and why, and offers to make it again; the "
                   "consultation and the three answers are kept. Nothing is asked a second time by itself.",
    ),
    # Alba's two calls (15.16, ruling 17; the details of run 12b; R30). Drafts, as the plan of run 12b gives them: the
    # area call writes a reasoning under 60 words and at most 17 names, about 220 tokens; the question call one under
    # 30 words and a question of about 15, about 80 tokens, the teaching patient's 300. The times are far above the
    # stored alarm's longest of 1.4 s; they are the door's limits, not the alarm's wait of ruling 10.
    "alba_area": Job(
        name="alba_area", prompt="alba_area", form="alba_area", frames=("alba_area",),
        max_tokens=600, timeout_s=20.0,
        on_failure="Alba asks for the areas once more; if that fails too, she hands over to the doctor and the areas "
                   "not reached are shown.",
    ),
    "alba_question": Job(
        name="alba_question", prompt="alba_question", form="alba_question", frames=("alba_question",),
        max_tokens=300, timeout_s=15.0,
        on_failure="Alba asks for her question once more; if that fails too, the area she is in is closed and she "
                   "moves on to the next (ruling 23).",
    ),
    # The red-flag call, a trial by the owner's word of 19 Dec 2026: the area call's own message and its limits.
    "alba_flags": Job(
        name="alba_flags", prompt="alba_flags", form="alba_flags", frames=("alba_area",),
        max_tokens=600, timeout_s=20.0,
        on_failure="Her history goes on with no red-flag list. Nothing is asked a second time.",
    ),
    # The two checks of a question a call wrote, before she speaks it (ruling 39): other words, one message and one form.
    "alba_check": Job(
        name="alba_check", prompt="alba_check", form="alba_check", frames=("alba_check",),
        max_tokens=200, timeout_s=10.0,
        on_failure="Alba speaks her question: a check that fails stops nothing.",
    ),
    "alba_second_check": Job(
        name="alba_second_check", prompt="alba_second_check", form="alba_check", frames=("alba_check",),
        max_tokens=200, timeout_s=10.0,
        on_failure="Alba speaks her question: a check that fails stops nothing.",
    ),
    # The note (15.10, The note): the transcript alone, no patient line (D3).
    "note": Job(
        name="note", prompt="note", form="note", frames=("note",),
        max_tokens=NOTE_MAX_TOKENS, timeout_s=NOTE_TIMEOUT_S,
        on_failure="The review page says the note could not be drafted and why; Draft the note is "
                   "offered. Nothing is asked a second time by itself.",
    ),
}


# The one call to a model that is no job of the table: the test of a connection to a cloud model (7.2; run 9b).
# It has no prompt file, no form and no frame; the record names its rows by this word.
TEST_JOB = "connection_test"


def job(name: str) -> Job:
    try:
        return JOBS[name]
    except KeyError:
        raise KeyError(f"no such job: {name}") from None
