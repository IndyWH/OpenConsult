"""Every sentence of Alba's part of the app, in one place (spec 15.15; the
details of run 11a). The owner's two sentences are his, letter for letter
(rulings 12 and 13); the rest are drafts of run 11a for his word."""

from __future__ import annotations

# The owner's words (15.15, ruling 12): once in a consultation, before her first tapped question.
TELLING = "Hello. I am Alba, a computer voice. Your doctor has asked me to ask you a question."
# The owner's words (15.15, ruling 13): the sound check in the section Alba of Settings.
SOUND_CHECK = "This is Alba. This is how I will sound to your patients. One, two, three, four, five."

# The owner's words of auto mode that her history uses in run 12b (15.16, ruling 16; 9.2; 9.7; D34; D35): the
# invitation, the opening of a signpost with his wording of each of the seventeen areas, and the hand-over, which
# names the user by the title and name the app holds (7.1).
INVITATION = "How can we help you today?"
SIGNPOST_OPENING = "I would now like to ask about"
HAND_OVER = "Thank you. Those are all my questions."
HAND_OVER_END = "will take over now."
AREAS = {
    "The presenting problem in detail": "this problem in a bit more detail",
    "General health": "your general health",
    "Heart and circulation": "your heart and circulation",
    "Chest and breathing": "your chest and breathing",
    "Stomach and bowels": "your stomach and bowels",
    "Urinary": "your waterworks",
    "Periods and pregnancy": "your periods",
    "Sexual health": "your sexual health",
    "Nerves, head and senses": "headaches, your eyesight and your nerves",
    "Joints and muscles": "your joints and muscles",
    "Skin": "your skin",
    "Mood and mental health": "how you have been feeling in yourself",
    "Past illnesses and operations": "your health in the past",
    "Medicines and allergies": "your medicines and any allergies",
    "Family history": "your family's health",
    "Home, work, smoking and alcohol": "home, work and day to day life",
    "Ideas, concerns and expectations": "what you have been thinking about all this",
}
# What her question call alone is told as its area in the second part of the presenting problem (15.16, ruling 51). It is no
# area: it stands outside AREAS, so the area call cannot choose it, no signpost says it, and the record keeps the area's name.
RED_FLAGS_AREA = "Red flags and safety questions"


def signpost(area: str) -> str:
    """Code builds the signpost from the fixed opening and the owner's wording; the model never writes it (9.7, 5)."""
    return f"{SIGNPOST_OPENING} {AREAS[area]}."


def hand_over(doctor: str) -> str:
    """The hand-over with the user's title and name, as in: ... Dr Example will take over now."""
    return f"{HAND_OVER} {doctor} {HAND_OVER_END}"


# Drafts of run 12b: how her history ended, for the doctor's side (the plan of run 12b, item 6).
ENDINGS = {
    "finished": "Every area chosen was covered, and the area call chose no more.",
    "wall": "The whole intended time was reached.",
    "area_failed": "The area call failed twice.",
}

VOICE_BUILDING = "Building the environment of Alba's voice in {folder}."
VOICE_BUILD_FAILED = "The environment of Alba's voice could not be built: {reason}"
VOICE_FETCHING = "Fetching Alba's voice ({revision}) into {folder}."
VOICE_FETCHED = "Fetched, {size}."
VOICE_FOUND = "Found, and it matches."
VOICE_FETCH_FAILED = "Alba's voice could not be fetched: {reason}"
VOICE_MISMATCH = "The file fetched does not match the pinned one; it was deleted."
VOICE_INSTALLED = "Alba's voice is installed."

VOICE_NOT_INSTALLED = "Alba's voice is not installed on this computer."
VOICE_OFF = "Alba's voice is switched off."
VOICE_NOT_READY = "Alba's voice is starting."
VOICE_STOPPED = "Alba's voice stopped: {reason}"

# The live page (the details of run 11a: drafts).
ASK_WITH_ALBA = "Ask with Alba"
STOP_ALBA = "Stop Alba"
ALBA_ASKED = "Alba asked"
ALBA_SAID = "Alba said"
ASKED = "Asked"
# Where the browser gives no name for the speaker or the microphone (a draft; the owner's word).
NOT_TOLD = "Not told by this browser"
STOPPED_BY_YOU = "(stopped by you)"
# How a part of her words that did not play to its end is marked wherever her words stand (drafts of run 11a).
NOT_REACHED = "(not said: stopped before it)"
NOT_PLAYED = "(not played in full: {reason})"
CUT_SHORT = "(may not have been heard in full)"
PLAY_FAILED = "Alba's voice could not be played: {reason}"
# Why a tap is switched off (R15), each a draft of run 11a.
TAP_NOT_INSTALLED = "Alba's voice is not installed on this computer."
TAP_OFF_AT_START = "Alba's voice was off when this consultation started."
TAP_NO_CHECK = "The sound check has not passed for this speaker and microphone. Run it in Settings, Alba."
TAP_DEVICE_CHANGED = "The speaker or the microphone has changed since the sound check. Run it again in Settings, Alba."
# Drafts of run 11b (ruling 23): a failed check is kept and takes the taps off until a later one passes.
TAP_CHECK_FAILED = "The last sound check failed. Run it again in Settings, Alba."
CHECK_FAILED_ON = "The last sound check, on {date}, failed: speaker {speaker}, microphone {microphone}."
TAP_SPEAKING = "Alba is speaking."
TAP_NO_MICROPHONE = "The microphone has not started yet."
# A press the server refused (R15: never swallowed); the page shows it beside the questions.
TAP_NOT_FIT = "This question is not one Alba can ask."
TAP_GONE = "This question is no longer on the panel."
TAP_ASKED = "Alba has asked this question already."
TAP_STOPPED = "The consultation has stopped."

# The section Alba of Settings (15.15, ruling 10; the details of run 11a: drafts).
SECTION = "Alba"
SECTION_LINE = "Alba is the computer voice that asks a patient a question you tap on the live page."
USE_VOICE = "Use Alba's voice in consultations."
HOLDS_FROM_NEXT = "A change here holds from the next consultation you start."
INSTALL_WITH = "To install it, run: openconsult install-voice"
VOICE_IS_INSTALLED = "Alba's voice is installed: {voice}, Piper {version}."
SAVED_NOW_CHECK = "Saved. Now run the sound check."
CHECK_TITLE = "Sound check"
RUN_CHECK = "Run the sound check"
NO_CHECK_YET = "No sound check has passed yet."
CHECK_PASSED_ON = "Passed on {date}: speaker {speaker}, microphone {microphone}."
SPEAKER_NOT_TOLD = "This browser does not say which speaker it uses. If you change the speaker, run the check again."
CHECK_WAITS = "A consultation is running. The sound check waits until it has stopped."
CHECK_RUNNING = "A sound check is running in another page."
CHECK_NEEDS_SCRIPT = "The sound check runs only where the page's scripts run."
CHECK_LISTENING = "Listening to the room."
CHECK_SPEAKING = "Alba is speaking. Listen."
HEARD_CLEARLY = "Did you hear Alba clearly?"
YES = "Yes"
NO = "No"
CHECK_MEASURING = "Measuring."
# The result of a check: passed, or each way of failing with what to do.
CHECK_PASSED = "The sound check passed."
CHECK_NOT_CLEAR = "You did not hear Alba clearly. Turn the speaker up, or move it nearer to where the patient sits, and run the check again."
CHECK_NOT_HEARD = "The microphone did not hear Alba. Check that the speaker is on and not muted, then run the check again."
CHECK_TAIL_LONG = ("Alba's voice stays in the room for {tail} s, longer than {ceiling} s. Lower the speaker's volume or move the "
                   "microphone further from the speaker, then run the check again.")
CHECK_PLAY_FAILED = "The page could not play Alba's voice: {reason}."
CHECK_MIC_REFUSED = "The page could not open the microphone: {reason}."
CHECK_LINE_LOST = "The sound check lost its line to the app. Run the check again."
