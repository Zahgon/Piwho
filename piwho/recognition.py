# -*- coding: utf-8-*-

"""
Module contains speaker training and identification functions
"""
import os
import subprocess
import signal
import glob
import shlex
import time
import logging
import wave
import audioop
import re
import multiprocessing as mp

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# module to setup data files
from . import config

"""
Terminology:
    MARF internals: corresponds to the internal working and parameters
    of MARF.
    database: speakers.txt
    model : .gzbin file
"""


class SpeakerRecognizer(object):
    """
    This class holds data and functions for speaker training and
    recognition.
    """
    def __init__(self, dirpath=None):
        """
        :type dirpath: string
        :param dirpath: directory path for the wav file.

        """
        #: set current directory as default
        if dirpath is None:
            self.dirpath = os.getcwd()
        else:
            #: get absolute path of directory
            self.dirpath = os.path.abspath(dirpath)

        #: If true then read MARF's stdout and print as it is.
        #: Set True when there's something wrong with the output.
        self.debug = False

        self.last_trained_file = None
        self.last_recognized_file = None

        #: set speaker name for training the model
        self.speaker_name = None

        #: store current filepath
        self.filepath = None

        #: store likehood scores of each speaker
        self.scores = []

        #: set feature for MARF training and recognition
        self.feature = ' -endp -lpc -cheb'

    def train_new_data(self, filepath=None, speakername=None):
        """
        Train data with given wav file

        If the filepath is not given then the recently added file
        in directory passed in constructor will be used for training.

        MARF-internals- This will automatically create speakers.txt file
        if is not present.

        :param str filepath: path of the file or directory
         to be trained
        :param str speakername: speakername for the current file
        """
        pass

    def identify_speaker(self, audiofile=None):
        """
        Identify the speaker in the audio wav according to speakers.txt
        database and trained model.

        It will always return speaker name from the database as the
        MARF is a closed set framework.

        You can use function 'get_speaker_scores()' to print the
        likehood score for each speaker.

        If the audio filepath is not given then the recently added file
        in the directory 'dirpath' will be used for identification.

        :param str audiofile: audio file for the speaker identification
        :return: the identified speaker
        :Raises: ValueError, IndexError
        """
        pass


    def get_speaker_scores(self):
        """
        Returns a dictonary of speakers and their respective distances.

        get stored score values from 'self.scores' and
        split them into a list. get speaker list from
        database and combine each speaker with it's score value.

        These scores represents the distance of recognized audio file
        to the speakers from databse.

        Minimum the distance closer the speaker to the recognized file.

        :return: a dictionary
        :rtype: dictr
        """
        pass

    def get_speakers(self):
        """
        Parse speakers.txt file to get speaker names and return a list.

        :return: speaker list from database
        :raises: IOError
        """
        pass

    def _create_entry(self, speakername, filename):
        """
        Update the speakers.txt for each new audio file.
        Create speakers.txt if not exist.

        Find speakername in the file, if found, appends filename
        at the end of it otherwise create a new entry.

        :param str speakername: speaker name for training
        :param str filename: filename of audio file.
        :raises: IOError
        """
        pass

    def get_recently_added_file(self):
        """
        return recently added filename from the directory
        passed in constructor.

        :return: directory path of the file
        :rtype: string
        :raises: ValueError
        """
        pass

    def set_feature_option(self, feature=None):
        """
        set feature Extraction option for MARF
        """
        pass

    def _convert_file(self, src, dest=None):
        """
        convert wav into 8khz rate
        """
        pass

    def _is_good_wave(self, filename):
        """
        check if wav is in correct format for MARF.
        """
        pass

    def _start_subprocess(self, commandline):
        """
        Start a subprocess with the given commandline and wait for
        termination.

        :param str commandline: commandline string
        :return: output from stdout, stderr
        :rtype: list
        """
        pass


    def marf_feature_options(self):
        """
        Print MARF feature options which can be used for speaker training
        and recognition.
        """
        pass


class SpeakerService(FileSystemEventHandler):

    """
    Class that creates a background service to train model automatically.
    """

    def __init__(self, dirpath=None):
        """
        Invokes the SpeakerRecognizer constructor with params.

        :type: dirpath: string
        :param: path for the .wav file
        """
        self.proc = None
        self.sprecog = SpeakerRecognizer(dirpath)
        self.event = mp.Event()
        self.debug = False
        self.speaker_name = None

    def __run(self, event):
        """
        Create watchdog Observer object and start service
        """
        pass

    def start_service(self):
        """
        start speaker training service.
        """
        pass

    def stop_service(self):
        """
        stop speaker training service
        """
        pass

    @property
    def pid(self):
        """
        return pid of current process
        """
        pass

    @property
    def is_alive(self):
        """
        check if current process is alive
        """
        pass

    def on_created(self, event):
        """
        This method will be called on every
        FileCreateEvent of watchdog
        """
        pass

    def set_feature_option(self, feature=None):
        """
        set feature Extraction method for MARF
        """
        pass
