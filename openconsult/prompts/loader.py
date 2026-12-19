"""The one loader for the prompts folder (spec 5.1, 15.7). One prompt in
one file; the app and every bench read the same files. The fixed words
around the transcript live here too, as frames with {transcript} and
{stale} slots, so no sentence the model reads is typed in the code,
except the patient line.

A file's text is what it holds less its final line break, so an editor
that ends files with one does not change what the model reads.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

FOLDER = Path(__file__).parent

# The spec's approved wording of the two prompts, as sha256 of the text as it
# is read here (15.8, rulings 41 and 42). The word check compares the prompt
# sent against these; the test pins the files to them.
APPROVED = {
    "assessment": "437d7f32b3b020f8757ce96fdcf31ae4b85aef0b949e56f81546b3e200e1c6bb",
    "alarm": "1e05ffc8634b4093897ec53cd590111fbb2bdeac0abbd4462c8298f5582c9451",
}
# The label check's prompt and the note's are hashed as their file's bytes,
# with the one line break after the last line, as 15.9 ruling 17 and 15.10
# ruling 3 give them (the bench's way). The three files of the background
# (15.11 ruling 5; the plan review of 7a, point 1) the same way: the frame,
# the layout of one note, and the one line that marks a cut note. Together
# they are every word a model reads for the background; in 7a no call
# carries them.
APPROVED_BYTES = {
    "label_check": "262d1ef805d4b7a27a1823a71dd649b78d2cdb84da5ce570c8d7cd3d91de557a",
    "note": "0666c026d5ac8fa74f99434396709381214ee43cb70fe763a02c2bde2a284207",
    "background.frame": "48875847e78d1830e69a7bd4afccf0a975502af86dc4196189709470cdcf2fe3",
    "background.note": "79b41aaff3a95d4ae0b8c0d00e4e82f9fd6a9ce26f47ed711cf1d487dbfc08b7",
    "background.cut": "c00401b4a0a993c4f639ea9261517ac448106c6b84838e0711a98f26ae7c2b4e",
    # The two prompts of 8a (15.12, rulings 3 and 8), the two frames of the
    # detail The two letter frames, and the one line that masks an
    # Assessment line for the letter call (the plan of 8a, item 2).
    "letter": "220d61f00f0fc86cbb4f9010c0da7a38c9709724e6840bf19fa29167e9527332",
    "referrals": "5eab5bb56333fd5c4643dd482caa04afc9cb8a2c2ae922d69192ecaed5632962",
    "letter.frame": "727bf80252fcee71b5ee79b141a2264302afacc41d0c8414f80838fdb73475de",
    "referrals.frame": "af9401ac6241ef8dcdb665e5e49ac6279d444390002ba69442452d824359c4b8",
    "letter.withheld": "a0950641e45a39a87a8df02a5c3b4045c58a92fa7e7cd085c7a4e9766b5d6f26",
    # The summary prompt of 8b (15.12, ruling 7), its frame and the layout of
    # one passage (the detail The passages and the search; the plan of 8b,
    # item 5), and its form, v1's.
    "guideline": "7e07e0170f2f38ac06551fabd8cb67d66d9a0e21a2e4a507d82c20629975d94f",
    "guideline.frame": "4b07fd0dac1086c318c416c94a4fcebc1b41b857cb86bb1ff735fd15363f07e9",
    "guideline.passage": "c1bcff2265bdd94c9121c407fde08b33895e6d761167aa6630451f0ce5958227",
    "guideline.form": "a3fd2e5d0991fde7c0fcfcf6547bd68c9ff7d5c60bcce5fefd9930836872da9c",
    # The prompt for a doubtful drug name (15.9 ruling 18) and its form, moved byte for byte from the
    # bench's folder in 6c, and its frame, whose bytes are the label check's (15.10, the details of step 6c).
    "drug_name": "89fcdc35d7a6ea4ddf7cd9e1b7e96c3118fd7810013e857bd83f6bc7c3939963",
    "drug_name.form": "4574f7e5c6da63a82e9a67299d4fa3b76fefe84ac7dac1dfc3f5faa575f505b8",
    "drug_name.frame": "44f10e089af2ab4b4df272002604d35b0a678df6472949b193ba183bac1e0637",
    "label_check.frame": "44f10e089af2ab4b4df272002604d35b0a678df6472949b193ba183bac1e0637",
    # The thirteen files of teaching (15.14, rulings 10 to 13 and the details of run 10a): for each of the four
    # jobs its prompt, its frame and its form, and the one file of layouts by which a scenario is written into a frame.
    "teaching_case": "9b2f69bf784d5efede474d938b52df05d7b41d62e76df171e1b730a83f2bcbdc",
    "teaching_case.frame": "67b3c7995b61a29c4d4bd877fe42399dd3f8afeab7bcd79a1600323972418173",
    "teaching_case.form": "19dff9f5a29aeeb737675d0843b96e3883a382a600acbea0b91ff29fe754f8b3",
    "teaching_patient": "0da417e11f3f0ec8a64e5e665108232bb44a0a90894afa79e4daec70f2ec6f91",
    "teaching_patient.frame": "d6d9e6123cda044df97358b47e7129c18de43d02ebafabb631fcd2889be4ccc2",
    "teaching_patient.form": "125e7a1d0ac47d9e6d38892e738339ba19de9c5f8ce8b9989dcda345274c87b3",
    "teaching_examination": "f7f55378be26cb7a2140ba9172efeba6825603582763b8e630fe6379184b799d",
    "teaching_examination.frame": "a72b30bb29938f465f9ecc3b8196d588490bd4629c30950b1e5c28831730b837",
    "teaching_examination.form": "f78b0d586b5d13b04bb2f4ca168ce9a7e0eb8f87cf888e5786bdfbe6a58ff609",
    "teaching_feedback": "80a7797520dc7f0dba25caa6860d4eb4c47dc45833cc0de73761f1f065284626",
    "teaching_feedback.frame": "b968304515fe601e996a0b094af61af33f90d25480dc53680b5ef730d0078738",
    "teaching_feedback.form": "4a2aff46f4001194e6e2cdf557fc6f1ff17a11babf0ed02ed46384321b355012",
    "teaching.layout": "cc8051d49d1dcb1c84a171ff68a2db8e72c888a5e40972fc0c9fe24178d4af26",
    # The eight files of Alba's two calls (15.16, ruling 17; the details of run 12b): for each its prompt, its
    # frame and its form, the second form of the question call, and the one file of the patterns of every part.
    "alba_area": "d8c98e0b214f7cd10419a724c3dea0a6ea7409e682335ac9a7e01a15e6bf54bd",
    "alba_area.frame": "1c02f43b02938a368491a02ebe0962f08934af695f7e6d414571c7d06789c07c",
    "alba_area.form": "1e2544134c7bf6e1a0638fdbcfd4375cf317d928a533b364f94dbf11824e54ca",
    "alba_question": "2c9e0eb4402974c8e30d09cd1fa817012e63ece992a6ef0bfb26a04c17ae70cf",
    "alba_question.frame": "1002dbd7a7bbe5d2b02f09d35f6f8f691312bb8019a188329894e4b5f9bb6916",
    "alba_question.form": "a12344c1ac258dc642736a40c755ba3970157ea75887e5f3b24975ae628f6d3f",
    "alba_question.form.question_first": "99ac1b39b4ec4f37b078958fbe09d8c3afaeaac19d6fa1bc886c7f5f52f2c60b",
    # The red-flag call, a trial by the owner's word of 19 Dec 2026: its prompt and its form; its message is the area call's.
    "alba_flags": "085104d6b8621b8c7a9cd731a3deed61ad494d3968b6b21cb222acec57c5e1b6",
    "alba_flags.form": "efe81da6e825bf7e06630e3fa69794c18332d276a86078c7925e54156bc7fd75",
    # The two checks of a question before she speaks it (ruling 39): two prompts, one form and one frame for both.
    "alba_check": "19e89561cf6474415ae081eb04f7c9391f26508d602a0b1f0a575a23acd1a332",
    "alba_second_check": "6c8c859e83dcb609e3d7ad7fcbd23cf173c23fba099f446bcdad84c5c4c4fbbe",
    "alba_check.form": "78201a3c800f68fd3898fa0062aac7e62f20d4bd470e66c573bed8ead8f6989d",
    "alba_check.frame": "21aa69134c1af952d88a46872f9022fce5006e3ba2e3bfb87c7689b52e181b20",
    "alba.layout": "0b83421eb0ccb16613cef563ea5bb499224493e19b62f9a248b205b04c150164",
}


def _text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return text[:-1] if text.endswith("\n") else text


def prompt(name: str) -> str:
    return _text(FOLDER / f"{name}.prompt.txt")


def prompt_bytes(name: str) -> bytes:
    return (FOLDER / f"{name}.prompt.txt").read_bytes()


def form(name: str) -> dict:
    return json.loads(_text(FOLDER / f"{name}.form.json"))


def frame(name: str) -> str:
    return _text(FOLDER / f"{name}.frame.txt")


def file_text(name: str) -> str:
    """A prompt-folder file by its whole name less .txt (background.note)."""
    return _text(FOLDER / f"{name}.txt")


def file_bytes(name: str) -> bytes:
    return (FOLDER / f"{name}.txt").read_bytes()


def form_bytes(name: str) -> bytes:
    return (FOLDER / f"{name}.form.json").read_bytes()


def json_file(name: str) -> dict:
    """A JSON file by its whole name less .json, for a name that does not
    fit the form's pattern: alba_question.form.question_first (ruling 17)."""
    return json.loads(_text(FOLDER / f"{name}.json"))


def json_bytes(name: str) -> bytes:
    return (FOLDER / f"{name}.json").read_bytes()


def layout(name: str) -> dict:
    """A file of layouts (teaching.layout.json): every pattern by which a
    part is written into a frame, so that none is typed in the code."""
    return json.loads(_text(FOLDER / f"{name}.layout.json"))


def layout_bytes(name: str) -> bytes:
    return (FOLDER / f"{name}.layout.json").read_bytes()


def fill(frame_text: str, **slots: str) -> str:
    """Put the words into the slots. Plain replacement, so braces in a
    transcript are never read as slots."""
    for slot, value in slots.items():
        frame_text = frame_text.replace("{" + slot + "}", value)
    return frame_text


def fill_once(pattern: str, **slots) -> str:
    """Put the words into the slots in one pass: each slot named is
    replaced where the pattern holds it, and a value is never read again.
    A frame of teaching has many slots and holds what a learner typed, so
    braces in a value must never be taken for a later slot."""
    if not slots:
        return pattern
    names = "|".join(re.escape(name) for name in slots)
    return re.sub(r"\{(" + names + r")\}", lambda found: str(slots[found.group(1)]), pattern)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def every_prompt_file() -> list[Path]:
    """Every file the model may read, for the checks of R13 and R21."""
    return sorted(p for p in FOLDER.iterdir() if p.suffix in (".txt", ".json"))
