"""Every sentence of Alba's part of the app, in one place (spec 15.15; the
details of run 11a). The owner's two sentences are his, letter for letter
(rulings 12 and 13); the rest are drafts of run 11a for his word."""

from __future__ import annotations

# The owner's words (15.15, ruling 12): once in a consultation, before her first tapped question.
TELLING = "Hello. I am Alba, a computer voice. Your doctor has asked me to ask you a question."
# The owner's words (15.15, ruling 13): the sound check in the section Alba of Settings.
SOUND_CHECK = "This is Alba. This is how I will sound to your patients. One, two, three, four, five."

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
