# Princess Sophia picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 5.067, 2: 12.488, 3: 14.575, 4: 19.018, 5: 24.425, 6: 29.803, 7: 32.742, 8: 36.106, 9: 39.328, 10: 42.692, 11: 46.652, 12: 49.279, 13: 54.402, 14: 57.255}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # setting: left Skagway
SETTING_END = SENT[2]                    # snow blinded the canal
HOOP = SENT[4]
SLIP = SENT[4]                           # kept everyone aboard
BURST_SENT = 16.263                     # "struck" Vanderbilt Reef
BURST = 16.263
NOWARN = SENT[5]
BLAST = SENT[10]                         # storm lifts her off the reef
WALL = SENT[10] + 1.5
GALLONS = SENT[11]                       # all 343 lost (quiet)
WAVE = SENT[5]                           # rescue vessels gather
TEA = SENT[8]                            # toy boat
WAKE = SENT[11]
SNAP = 16.263                            # grounding impact
DIED2 = SENT[12]
LUCKILY = SENT[6]
UNLUCKY = SENT[7]
VAT = SENT[9]
HOOPS = SENT[8]
STRAIN = SENT[7]                         # wind and tide tearing
BALLOON = SENT[8]                        # bathtub analogy
POP = SENT[9]                            # wave lifts it sideways
AFTER = SENT[12]                         # reef light placed
CENTURY = SENT[13]
THEATRE = SENT[13]                       # foremast / memorial
STILL = SENT[14]                         # dog reached shore
END = DUR

# music dropout: silent from the grounding impact through the wait,
# returning at "Luckily" (deadpan double line).
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
