"""The stand-in's mark (spec 15.15, ruling 36; the details of run 11b): a
tick on the Start screen that the patient is the stand-in, a test voice,
stored on the consultation's row (tables version 16) and shown on the
live page, the review page and the patient page's list. Made-up patients,
a made-up engine and worker; no voice."""

from openconsult import schema, words
from openconsult.consult.consultations import Consultations
from openconsult.db import open_database
from tests.test_start import PATIENT, TICKS, app_with


def test_6_5_a_folder_of_version_15_comes_forward_to_16_with_every_older_consultation_not_the_stand_in(tmp_path, monkeypatch, clock):
    monkeypatch.setattr(schema, "VERSION", 15)
    old = open_database(tmp_path / "openconsult.db")
    old.execute("INSERT INTO patient (name, date_of_birth, sex, created_at) VALUES ('Made-up', '1990-01-01', 'F', 't')")
    cid = Consultations(old, clock).start(1, 15, "nemotron", "vllm", None, "tag", None, 2)
    before = {t: [tuple(r) for r in old.query(f"SELECT * FROM {t}")] for t in set(old.tables()) - {"schema_version"}}
    tables = set(old.tables())
    old.close()
    monkeypatch.setattr(schema, "VERSION", 16)
    new = open_database(tmp_path / "openconsult.db")
    assert new.version() == 16 and set(new.tables()) == tables
    after = {t: [tuple(r) for r in new.query(f"SELECT * FROM {t}")] for t in tables - {"schema_version"}}
    assert {t: v for t, v in after.items() if t != "consultation"} == {t: v for t, v in before.items() if t != "consultation"}
    assert [row[:-1] for row in after["consultation"]] == before["consultation"] and [row[-1] for row in after["consultation"]] == [0]
    assert Consultations(new, clock).get(cid)["standin"] == 0
    new.close()


def _started(tmp_path, clock, machine, standin):
    app, client = app_with(tmp_path, clock, machine)
    assert client.post("/patients", data=PATIENT).status_code == 303
    start = client.get("/consultations/start/1").text
    assert f'name="standin" value="yes" id="standin">{words.TICK_STANDIN}' in start
    assert client.post("/consultations/start/1", data={**TICKS, **({"standin": "yes"} if standin else {})}).status_code == 303
    return app, client


def test_ruling_36_the_tick_is_stored_carried_in_the_state_and_shown_on_the_live_page(tmp_path, clock, machine):
    app, client = _started(tmp_path, clock, machine, standin=True)
    assert app.state.parts.consultations.get(1)["standin"] == 1
    assert app.state.parts.running[1].page_state()["standin"] is True
    live = client.get("/consultations/1").text
    assert f'id="standin-line">{words.STANDIN_LINE_LIVE}' in live and words.STANDIN_LINE not in live   # is, while it runs
    listed = client.get("/patients/1").text
    assert words.STANDIN_IN_LIST in listed


def test_ruling_36_without_the_tick_the_row_is_0_and_no_page_says_it(tmp_path, clock, machine):
    app, client = _started(tmp_path, clock, machine, standin=False)
    assert app.state.parts.consultations.get(1)["standin"] == 0
    assert app.state.parts.running[1].page_state()["standin"] is False
    assert "standin-line" not in client.get("/consultations/1").text
    assert words.STANDIN_IN_LIST not in client.get("/patients/1").text


def test_ruling_36_the_review_page_says_it_at_the_top(tmp_path, clock, machine):
    from tests.test_review_page import reviewed        # a consultation brought to its review, as the review's own tests do
    app, client, _ = reviewed(tmp_path, clock, machine)
    page = client.get("/consultations/1").text
    assert "standin-line" not in page
    app.state.parts.consultations._db.execute("UPDATE consultation SET standin = 1 WHERE id = 1")
    page = client.get("/consultations/1").text
    assert page.index(f'id="standin-line">{words.STANDIN_LINE}') < page.index('id="ran-with"')   # was, after
    assert words.STANDIN_LINE_LIVE not in page
