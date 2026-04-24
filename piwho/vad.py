import pyaudio
import wave
import audioop
from collections import deque
import time
import math
import datetime


# Microphone stream config.
CHUNK = 1024  # CHUNKS of bytes to read each time from mic
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 8000

# The threshold intensity that defines silence
# and noise signal (an int. lower than THRESHOLD is silence).
THRESHOLD = 2400

# Silence limit in seconds. The max ammount of seconds where
# only silence is recorded. When this time passes the
# recording finishes and the file is delivered.
SILENCE_LIMIT = 0.6

# Previous audio (in seconds) to prepend. When noise
# is detected, how much of previously recorded audio is
# prepended. This helps to prevent chopping the beggining
# of the phrase.
PREV_AUDIO = 0.3


def record(threshold=THRESHOLD, silence=SILENCE_LIMIT):
    """
    Listens to Microphone, records voice until phrase ends.

    A "phrase" is sound surrounded by silence (according to threshold).

    :param int threshold: Intensity value that defines silence.
      lower than threshold is silence.
    :param silence: Max ammount of seconds where only silence is
      recorded. When this time passes the recording finishes.
    """
    pass


def save_audio(data, params):
    """ Saves mic data to wav file."""
    pass

def gettime():
    """
    Return timestamp string.
    """
    pass
