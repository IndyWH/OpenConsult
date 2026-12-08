"""Every sentence the stand-in's install and tool say: the drafts of the plan
of run 11b (item 12), letter for letter, and a few more of the run's own,
marked. The tool speaks no sentence of its own aloud: what it says is the
patient job's reply alone."""

PROTOTYPE = "OpenConsult stand-in patient: a test tool. Acted consultations only, never real patients."

# The install.
BUILDING = "Building the stand-in's voice program in {folder}."
FETCHING = "Fetching the open weights ({revision}) into {folder}."
FETCHED = "Fetched, {size}."
FOUND = "Found, and it matches."
MISMATCH = "The file fetched does not match the pinned one; it was deleted."
INSTALLED = "The stand-in's voice program is ready."
# The run's own drafts, for what the plan did not name.
FOLDER_REFUSED = "The stand-in's voice program may not go in {place}. Give it a folder of its own."
BUILD_FAILED = "The stand-in's voice program could not be built: {reason}"
FETCH_FAILED = "The open weights could not be fetched: {reason}"

# The tool.
PASSWORD_ASK = "Password for the app at {address}: "
SIGNED_IN = "Signed in."
SIGN_IN_REFUSED = "The password was not accepted."
WAITING = "Waiting for a live consultation marked as the stand-in's."
NOT_MARKED = "Consultation {n} is not marked as the stand-in's. I stay silent in it."
PLAYING = "Consultation {n}: I am the patient of case {case}, in voice {voice}."
HEARD_DOCTOR = "Heard the doctor (line {n})."
HEARD_ALBA = "Heard Alba's question."
ANSWERING = "Answering."
SPOKE = "Spoke, {seconds} s."
NO_REPLY = "No reply came ({reason}). I say nothing and wait for the next line."
ENDED = "Consultation {n} has stopped. Ending."
STOPPED = "Stopped."
NO_PLAYER = "pw-play is not on this computer, so I cannot speak."
# Mail 10 of run 11b, a draft: the player did not take a moment of silence at the start.
PLAYER_REFUSED = ("pw-play did not take a moment of silence, so nobody would hear me. "
                  "I end here, before signing in.")
NOT_BUILT = "The voice program is not built: run openconsult-bench standin-install --folder DIR"
# Mail 16 of run 11b, drafts: the ear on the room.
EAR_LISTENING = ("I listen to the room's level on the default microphone, to hear when the doctor has stopped. "
                 "I keep nothing: no sound and no words, only the level of the moment.")
EAR_UNOPENED = ("The default microphone could not be opened ({reason}). I wait as before: one second after none of "
                "the doctor's words is still being written.")
# The run's own drafts, for what the plan did not name (the plan review's points 7a and 9a).
PASSWORD_NO_TERMINAL = "No terminal: I read the password from one line of my input, once."
VOICE_CHOSEN = "No voice was named, so I take {voice}: {why}."
VOICE_WHY_FITS = "the first voice of the cast whose label fits the patient, {sex} and {older}"
VOICE_WHY_SEX = "no voice of the cast is labelled {sex} and {older}, so the first {sex} voice whose age is not labelled"
VOICE_WHY_ANY = "no voice of the cast fits the patient's age, so the first {sex} voice"
VOICE_NONE = "No voice of the cast is labelled {sex}. Name one with --voice."
VOICE_NOT_SAVED = "The voice {voice} has no saved file in {folder}."
RECORD_REFUSED = "The record may not go in {place}. Give it a folder of its own."
VOICE_READY = "The voice is ready, loaded in {seconds} s, on {cores}."
