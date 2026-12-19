"""The eight files of Alba's two calls (spec 15.16, ruling 17; the details of
run 12b): the owner's words byte for byte, pinned by the sha256 the stage
prompt gives, and the two jobs of the door that read them."""

import hashlib

from openconsult.llm.jobs import job
from openconsult.prompts import loader

# The sha256 of each file's bytes, as the stage prompt of run 12b lists them.
EIGHT = {
    "alba_area": ("alba_area.prompt.txt", "d8c98e0b214f7cd10419a724c3dea0a6ea7409e682335ac9a7e01a15e6bf54bd"),
    "alba_area.frame": ("alba_area.frame.txt", "1c02f43b02938a368491a02ebe0962f08934af695f7e6d414571c7d06789c07c"),
    "alba_area.form": ("alba_area.form.json", "1e2544134c7bf6e1a0638fdbcfd4375cf317d928a533b364f94dbf11824e54ca"),
    "alba_question": ("alba_question.prompt.txt", "2c9e0eb4402974c8e30d09cd1fa817012e63ece992a6ef0bfb26a04c17ae70cf"),
    "alba_question.frame": ("alba_question.frame.txt", "1002dbd7a7bbe5d2b02f09d35f6f8f691312bb8019a188329894e4b5f9bb6916"),
    "alba_question.form": ("alba_question.form.json", "a12344c1ac258dc642736a40c755ba3970157ea75887e5f3b24975ae628f6d3f"),
    "alba_question.form.question_first": ("alba_question.form.question_first.json",
                                          "99ac1b39b4ec4f37b078958fbe09d8c3afaeaac19d6fa1bc886c7f5f52f2c60b"),
    # The layout as the owner's words of 19 Dec 2026 give it (mail 13 of run 12b): the pattern considered is the trial's.
    "alba.layout": ("alba.layout.json", "0b83421eb0ccb16613cef563ea5bb499224493e19b62f9a248b205b04c150164"),
}


def test_15_16_ruling_17_the_eight_files_are_the_approved_bytes_and_the_second_form_is_read_by_its_name():
    for key, (name, digest) in EIGHT.items():
        data = (loader.FOLDER / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == digest == loader.APPROVED_BYTES[key], name
        assert data.endswith(b"\n") and not data.endswith(b"\n\n"), name
    # The second form has a name the form's pattern cannot read: it is read by its whole name.
    first = loader.json_file("alba_question.form.question_first")
    assert hashlib.sha256(loader.json_bytes("alba_question.form.question_first")).hexdigest() == EIGHT[
        "alba_question.form.question_first"][1]
    assert list(first["properties"]) == first["required"] == ["nothing_more", "question", "reasoning"]
    plain = loader.form("alba_question")
    assert list(plain["properties"]) == plain["required"] == ["reasoning", "nothing_more", "question"]
    # The layout holds every pattern by which a part is written into the two frames.
    assert sorted(loader.layout("alba")) == ["area", "areas_many", "areas_one", "barred", "condition",
                                             "considered", "empty",
                                             "kind_closed", "kind_open",
                                             "pair", "pair_in_transcript", "pair_no_answer", "passed_many",
                                             "passed_one", "time", "time_used"]
    assert loader.frame("alba_area").count("{") == 5 and loader.frame("alba_question").count("{") == 8


def test_15_16_details_of_12b_the_two_jobs_read_the_files_with_their_limits_as_drafts():
    area, question = job("alba_area"), job("alba_question")
    assert (area.prompt, area.form, area.frames, area.max_tokens, area.timeout_s) == (
        "alba_area", "alba_area", ("alba_area",), 600, 20.0)
    assert (question.prompt, question.form, question.frames, question.max_tokens, question.timeout_s) == (
        "alba_question", "alba_question", ("alba_question",), 300, 15.0)
    assert area.on_failure and question.on_failure
    assert loader.prompt("alba_area").startswith("You plan the history that Alba takes.")
    assert loader.prompt("alba_question").startswith("You write the next question for Alba.")
