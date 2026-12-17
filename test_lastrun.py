#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.5),
    on December 17, 2026, at 09:51
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard
import psychopy.hardware.speaker

# Run 'Before Experiment' code from codeConnection
import brainflow.board_shim
from brainflow.data_filter import DataFilter
import time
# set audio backend
sound.Sound.backend = 'sounddevice'
hardware.speaker.SpeakerDevice.backend = 'sounddevice'
# Run 'Before Experiment' code from codeRectangle
#flashDuration = nrFrames * frameDuration

#for example:
#frameDuration = 1000/240 = 4.16 ms per frame
#so flashDuration = 4.16 ms * 30 (nrFrames) = 125 ms
#we tune the hyperparamter to make the flash faster/slower

#sau putem calcula cate frameuri ne trebuie pentru un desiredFlashDuration
#__desiredFlashDuration = nrFrames * frameDuration (ms)
# nrFrames = __desiredFlashDuration / frameDuration

refreshRate = 240
desiredFlashDuration = 50 #ms
gapDuration = 0.6 #secunde

frameDuration = 1000/refreshRate #ms

nrFrames = desiredFlashDuration / frameDuration #int

nrFrameGap = (gapDuration * 1000) / frameDuration # ms

print(nrFrameGap)

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.2.5'
expName = 'EEGP600'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': '',
    'sesiune': '',
    'cod': '',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = (1024, 768)
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s/%s_ses%s_%s_%s' % (expInfo['participant'], expInfo['participant'], expInfo['sesiune'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='F:\\PyschoPy\\Experiments\\test_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=True, allowStencil=False,
            monitor='testMonitor', color=(-1.0000, -1.0000, -1.0000), colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = (-1.0000, -1.0000, -1.0000)
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "WelcomeScreen" ---
    textWelcomeMessage = visual.TextStim(win=win, name='textWelcomeMessage',
        text='Buna! Acesta este un experiment EEG cu Rapid Serial Visual Presentation (RSVP).',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color=(1.0000, 1.0000, 1.0000), colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    textWelcomeMessage2 = visual.TextStim(win=win, name='textWelcomeMessage2',
        text='In curand se vor afisa cuvinte din propozitii, pe rand, la o viteza de 0.3 s. Sarcina voastra este sa cititi cuvintele, sa le procesati relativ repede, si la final sa alegeti daca propozitia este corecta sau nu.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color=(1.0000, 1.0000, 1.0000), colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    text_2 = visual.TextStim(win=win, name='text_2',
        text='Va rugam sa nu clipiti si sa nu va miscati ochii in momentul citirii cuvintelor. Ramaneti cu privirea fixata pe pozitia + ului care apare la inceput de propozitie. In momentul in care ajungeti la decizia finala, aveti voie sa clipiti/miscati. ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    textWelcomePressSpace = visual.TextStim(win=win, name='textWelcomePressSpace',
        text='Press [SPACE] to start.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    keyWelcome = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    # Run 'Begin Experiment' code from codeConnection
    #BrainFlow data acqusition API is board agnostic, 
    #so to select a specific board you need to pass 
    #BrainFlow’s board id to BoardShim’s constructor and 
    #an instance of BrainFlowInputParams structure which 
    #should hold information for your specific board.
    
    cytonBoardId = brainflow.board_shim.BoardIds(0) #cytonId
    
    cytonParams = brainflow.board_shim.BrainFlowInputParams() #default params
    cytonParams.serial_port = "COM3" #nume port dongle
    
    cytonBoard = brainflow.board_shim.BoardShim(cytonBoardId, cytonParams) #obiectul propriu zis
    
    cytonBoard.prepare_session() #deschide conexiune cu cyton
    
    cytonBoard.config_board("/3") #digital auxiliarry mode
    
    cytonBoard.start_stream() #incepe stream de date
    
    time.sleep(1)
    if cytonBoard.get_board_data_count() == 0:
        raise RuntimeError("Cyton nu trimite date")
    
    eegFile = thisExp.dataFileName + "_eeg.csv"
    
    
    # salvează ultimul segment EEG și închide placa (la final și la Escape)
    def closeEEG():
        if not cytonBoard.is_prepared():          # deja închisă → nu mai face nimic
            return
        dataEEG = cytonBoard.get_board_data()     # ce a rămas în buffer
        if dataEEG.shape[1] > 0:                  # scrie doar dacă există date
            DataFilter.write_file(dataEEG, eegFile, "a")
        cytonBoard.stop_stream()
        cytonBoard.release_session()
    
    runAtExit.append(closeEEG)
    
    
    
    # --- Initialize components for Routine "blank500" ---
    textBlank500 = visual.TextStim(win=win, name='textBlank500',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "Pauza_Ochi" ---
    text_3 = visual.TextStim(win=win, name='text_3',
        text='Pentru calibrarea conexiunii va rugam sa stati un minut cu ochii deschisi pana cand veti auzi un BEEP. Apoi inca un minut cu ochii inchisi, pana la auzirea aceluiasi BEEP.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    spaceContinue = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    text_4 = visual.TextStim(win=win, name='text_4',
        text='Press [SPACE] to start the calibration.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    
    # --- Initialize components for Routine "OchiDeschisi" ---
    OchiDeschisiText = visual.TextStim(win=win, name='OchiDeschisiText',
        text='TINE OCHI DESCHISI!',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    BEEP = sound.Sound(
        'A', 
        secs=1, 
        stereo=True, 
        hamming=True, 
        speaker=None,    name='BEEP'
    )
    BEEP.setVolume(1.0)
    text_5 = visual.TextStim(win=win, name='text_5',
        text='Press [SPACE] to continute calibration.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    key = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "OchiInchisi" ---
    text_6 = visual.TextStim(win=win, name='text_6',
        text='INCHIDE OCHII',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    sound_1 = sound.Sound(
        'A', 
        secs=1, 
        stereo=True, 
        hamming=True, 
        speaker=None,    name='sound_1'
    )
    sound_1.setVolume(1.0)
    text_7 = visual.TextStim(win=win, name='text_7',
        text='Multumim! Press [SPACE] to start the experiment.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    key_resp = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "calibrareFlash" ---
    text_8 = visual.TextStim(win=win, name='text_8',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "trainSentences" ---
    calibrationText = visual.TextStim(win=win, name='calibrationText',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.3, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from codeWords
    import random as pyrandom
    
    #luam primele 300 de randuri din document 
    rows = data.importConditions('roblimp_6435.csv', selection ='0:200')
    
    #impartim cele 400 de propozitii in doua liste
    numeParticipant = expInfo['participant'].strip().lower()
    rng = pyrandom.Random(numeParticipant) #seed
    
    indici = list(range(len(rows)))
    rng.shuffle(indici)
    
    multime1 = set(indici[: len(rows)//2])
    
    A = [{'idd' : i, 'versiune' : 'corect' if i in multime1 else 'gresit'} for i in range(len(rows))]
    B = [{'idd' : i, 'versiune' : 'gresit' if i in multime1 else 'corect'} for i in range(len(rows))]
    
    rng.shuffle(A)
    rng.shuffle(B)
    
    propozitii = A + B
    
    # --- Initialize components for Routine "trailCuvinte" ---
    textCuvant = visual.TextStim(win=win, name='textCuvant',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from codeRectangle
    #gets the size of the screen si pozitioneaza rectangle-ul bottom right
    w, h = win.size
    s = 100 #size of rectangle
    margin = 10
    square = visual.Rect(
        win, width = s, height = s, units = "pix",
        pos = (w/2 - s/2 - margin ,-h/2 + s/2 + margin),
        fillColor = 'white', lineColor = None
        )
    
    # --- Initialize components for Routine "blank200" ---
    text2 = visual.TextStim(win=win, name='text2',
        text=' ',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "blank500" ---
    textBlank500 = visual.TextStim(win=win, name='textBlank500',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "Feedback" ---
    text = visual.TextStim(win=win, name='text',
        text='A fost propozitia corecta?',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    buttonProp1 = visual.ButtonStim(win, 
        text='', font='Arvo',
        pos=(-0.4, 0),
        letterHeight=0.05,
        size=(0.3, 0.3), 
        ori=0.0
        ,borderWidth=0.0,
        fillColor=(-0.2157, 0.1686, 0.8588), borderColor=None,
        color=(1.0000, 1.0000, 1.0000), colorSpace='rgb',
        opacity=None,
        bold=True, italic=False,
        padding=None,
        anchor='center',
        name='buttonProp1',
        depth=-1
    )
    buttonProp1.buttonClock = core.Clock()
    buttonProp2 = visual.ButtonStim(win, 
        text='', font='Arvo',
        pos=(0.4, 0),
        letterHeight=0.05,
        size=(0.3, 0.3), 
        ori=0.0
        ,borderWidth=0.0,
        fillColor=(-0.2157, 0.1686, 0.8588), borderColor=None,
        color=(1.0000, 1.0000, 1.0000), colorSpace='rgb',
        opacity=None,
        bold=True, italic=False,
        padding=None,
        anchor='center',
        name='buttonProp2',
        depth=-2
    )
    buttonProp2.buttonClock = core.Clock()
    
    # --- Initialize components for Routine "PauseScreen" ---
    keyPause = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    textPauseScreen = visual.TextStim(win=win, name='textPauseScreen',
        text='Press [SPACE] to continue.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "GoodByeScreen" ---
    textGoodBye = visual.TextStim(win=win, name='textGoodBye',
        text='Multumim pentru timpul acordat.\n\nPress SPACE to end the session.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    keyGoodBye = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "WelcomeScreen" ---
    # create an object to store info about Routine WelcomeScreen
    WelcomeScreen = data.Routine(
        name='WelcomeScreen',
        components=[textWelcomeMessage, textWelcomeMessage2, text_2, textWelcomePressSpace, keyWelcome],
    )
    WelcomeScreen.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for keyWelcome
    keyWelcome.keys = []
    keyWelcome.rt = []
    _keyWelcome_allKeys = []
    # store start times for WelcomeScreen
    WelcomeScreen.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    WelcomeScreen.tStart = globalClock.getTime(format='float')
    WelcomeScreen.status = STARTED
    thisExp.addData('WelcomeScreen.started', WelcomeScreen.tStart)
    WelcomeScreen.maxDuration = None
    # keep track of which components have finished
    WelcomeScreenComponents = WelcomeScreen.components
    for thisComponent in WelcomeScreen.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "WelcomeScreen" ---
    thisExp.currentRoutine = WelcomeScreen
    WelcomeScreen.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *textWelcomeMessage* updates
        
        # if textWelcomeMessage is starting this frame...
        if textWelcomeMessage.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            textWelcomeMessage.frameNStart = frameN  # exact frame index
            textWelcomeMessage.tStart = t  # local t and not account for scr refresh
            textWelcomeMessage.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(textWelcomeMessage, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'textWelcomeMessage.started')
            # update status
            textWelcomeMessage.status = STARTED
            textWelcomeMessage.setAutoDraw(True)
        
        # if textWelcomeMessage is active this frame...
        if textWelcomeMessage.status == STARTED:
            # update params
            pass
        
        # if textWelcomeMessage is stopping this frame...
        if textWelcomeMessage.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > textWelcomeMessage.tStartRefresh + 5-frameTolerance:
                # keep track of stop time/frame for later
                textWelcomeMessage.tStop = t  # not accounting for scr refresh
                textWelcomeMessage.tStopRefresh = tThisFlipGlobal  # on global time
                textWelcomeMessage.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'textWelcomeMessage.stopped')
                # update status
                textWelcomeMessage.status = FINISHED
                textWelcomeMessage.setAutoDraw(False)
        
        # *textWelcomeMessage2* updates
        
        # if textWelcomeMessage2 is starting this frame...
        if textWelcomeMessage2.status == NOT_STARTED and tThisFlip >= 5-frameTolerance:
            # keep track of start time/frame for later
            textWelcomeMessage2.frameNStart = frameN  # exact frame index
            textWelcomeMessage2.tStart = t  # local t and not account for scr refresh
            textWelcomeMessage2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(textWelcomeMessage2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'textWelcomeMessage2.started')
            # update status
            textWelcomeMessage2.status = STARTED
            textWelcomeMessage2.setAutoDraw(True)
        
        # if textWelcomeMessage2 is active this frame...
        if textWelcomeMessage2.status == STARTED:
            # update params
            pass
        
        # if textWelcomeMessage2 is stopping this frame...
        if textWelcomeMessage2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > textWelcomeMessage2.tStartRefresh + 15-frameTolerance:
                # keep track of stop time/frame for later
                textWelcomeMessage2.tStop = t  # not accounting for scr refresh
                textWelcomeMessage2.tStopRefresh = tThisFlipGlobal  # on global time
                textWelcomeMessage2.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'textWelcomeMessage2.stopped')
                # update status
                textWelcomeMessage2.status = FINISHED
                textWelcomeMessage2.setAutoDraw(False)
        
        # *text_2* updates
        
        # if text_2 is starting this frame...
        if text_2.status == NOT_STARTED and tThisFlip >= 20-frameTolerance:
            # keep track of start time/frame for later
            text_2.frameNStart = frameN  # exact frame index
            text_2.tStart = t  # local t and not account for scr refresh
            text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_2.started')
            # update status
            text_2.status = STARTED
            text_2.setAutoDraw(True)
        
        # if text_2 is active this frame...
        if text_2.status == STARTED:
            # update params
            pass
        
        # if text_2 is stopping this frame...
        if text_2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_2.tStartRefresh + 15-frameTolerance:
                # keep track of stop time/frame for later
                text_2.tStop = t  # not accounting for scr refresh
                text_2.tStopRefresh = tThisFlipGlobal  # on global time
                text_2.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_2.stopped')
                # update status
                text_2.status = FINISHED
                text_2.setAutoDraw(False)
        
        # *textWelcomePressSpace* updates
        
        # if textWelcomePressSpace is starting this frame...
        if textWelcomePressSpace.status == NOT_STARTED and tThisFlip >= 35-frameTolerance:
            # keep track of start time/frame for later
            textWelcomePressSpace.frameNStart = frameN  # exact frame index
            textWelcomePressSpace.tStart = t  # local t and not account for scr refresh
            textWelcomePressSpace.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(textWelcomePressSpace, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'textWelcomePressSpace.started')
            # update status
            textWelcomePressSpace.status = STARTED
            textWelcomePressSpace.setAutoDraw(True)
        
        # if textWelcomePressSpace is active this frame...
        if textWelcomePressSpace.status == STARTED:
            # update params
            pass
        
        # *keyWelcome* updates
        waitOnFlip = False
        
        # if keyWelcome is starting this frame...
        if keyWelcome.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            keyWelcome.frameNStart = frameN  # exact frame index
            keyWelcome.tStart = t  # local t and not account for scr refresh
            keyWelcome.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(keyWelcome, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'keyWelcome.started')
            # update status
            keyWelcome.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(keyWelcome.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(keyWelcome.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if keyWelcome.status == STARTED and not waitOnFlip:
            theseKeys = keyWelcome.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _keyWelcome_allKeys.extend(theseKeys)
            if len(_keyWelcome_allKeys):
                keyWelcome.keys = _keyWelcome_allKeys[-1].name  # just the last key pressed
                keyWelcome.rt = _keyWelcome_allKeys[-1].rt
                keyWelcome.duration = _keyWelcome_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=WelcomeScreen,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            WelcomeScreen.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if WelcomeScreen.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in WelcomeScreen.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "WelcomeScreen" ---
    for thisComponent in WelcomeScreen.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for WelcomeScreen
    WelcomeScreen.tStop = globalClock.getTime(format='float')
    WelcomeScreen.tStopRefresh = tThisFlipGlobal
    thisExp.addData('WelcomeScreen.stopped', WelcomeScreen.tStop)
    # check responses
    if keyWelcome.keys in ['', [], None]:  # No response was made
        keyWelcome.keys = None
    thisExp.addData('keyWelcome.keys',keyWelcome.keys)
    if keyWelcome.keys != None:  # we had a response
        thisExp.addData('keyWelcome.rt', keyWelcome.rt)
        thisExp.addData('keyWelcome.duration', keyWelcome.duration)
    thisExp.nextEntry()
    # the Routine "WelcomeScreen" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "blank500" ---
    # create an object to store info about Routine blank500
    blank500 = data.Routine(
        name='blank500',
        components=[textBlank500],
    )
    blank500.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for blank500
    blank500.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    blank500.tStart = globalClock.getTime(format='float')
    blank500.status = STARTED
    thisExp.addData('blank500.started', blank500.tStart)
    blank500.maxDuration = None
    # keep track of which components have finished
    blank500Components = blank500.components
    for thisComponent in blank500.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "blank500" ---
    thisExp.currentRoutine = blank500
    blank500.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 0.5:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *textBlank500* updates
        
        # if textBlank500 is starting this frame...
        if textBlank500.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            textBlank500.frameNStart = frameN  # exact frame index
            textBlank500.tStart = t  # local t and not account for scr refresh
            textBlank500.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(textBlank500, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'textBlank500.started')
            # update status
            textBlank500.status = STARTED
            textBlank500.setAutoDraw(True)
        
        # if textBlank500 is active this frame...
        if textBlank500.status == STARTED:
            # update params
            pass
        
        # if textBlank500 is stopping this frame...
        if textBlank500.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > textBlank500.tStartRefresh + 0.5-frameTolerance:
                # keep track of stop time/frame for later
                textBlank500.tStop = t  # not accounting for scr refresh
                textBlank500.tStopRefresh = tThisFlipGlobal  # on global time
                textBlank500.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'textBlank500.stopped')
                # update status
                textBlank500.status = FINISHED
                textBlank500.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=blank500,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            blank500.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if blank500.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in blank500.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "blank500" ---
    for thisComponent in blank500.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for blank500
    blank500.tStop = globalClock.getTime(format='float')
    blank500.tStopRefresh = tThisFlipGlobal
    thisExp.addData('blank500.stopped', blank500.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if blank500.maxDurationReached:
        routineTimer.addTime(-blank500.maxDuration)
    elif blank500.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-0.500000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "Pauza_Ochi" ---
    # create an object to store info about Routine Pauza_Ochi
    Pauza_Ochi = data.Routine(
        name='Pauza_Ochi',
        components=[text_3, spaceContinue, text_4],
    )
    Pauza_Ochi.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for spaceContinue
    spaceContinue.keys = []
    spaceContinue.rt = []
    _spaceContinue_allKeys = []
    # store start times for Pauza_Ochi
    Pauza_Ochi.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Pauza_Ochi.tStart = globalClock.getTime(format='float')
    Pauza_Ochi.status = STARTED
    thisExp.addData('Pauza_Ochi.started', Pauza_Ochi.tStart)
    Pauza_Ochi.maxDuration = None
    # keep track of which components have finished
    Pauza_OchiComponents = Pauza_Ochi.components
    for thisComponent in Pauza_Ochi.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Pauza_Ochi" ---
    thisExp.currentRoutine = Pauza_Ochi
    Pauza_Ochi.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_3* updates
        
        # if text_3 is starting this frame...
        if text_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_3.frameNStart = frameN  # exact frame index
            text_3.tStart = t  # local t and not account for scr refresh
            text_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_3.started')
            # update status
            text_3.status = STARTED
            text_3.setAutoDraw(True)
        
        # if text_3 is active this frame...
        if text_3.status == STARTED:
            # update params
            pass
        
        # if text_3 is stopping this frame...
        if text_3.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_3.tStartRefresh + 10-frameTolerance:
                # keep track of stop time/frame for later
                text_3.tStop = t  # not accounting for scr refresh
                text_3.tStopRefresh = tThisFlipGlobal  # on global time
                text_3.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_3.stopped')
                # update status
                text_3.status = FINISHED
                text_3.setAutoDraw(False)
        
        # *spaceContinue* updates
        waitOnFlip = False
        
        # if spaceContinue is starting this frame...
        if spaceContinue.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            spaceContinue.frameNStart = frameN  # exact frame index
            spaceContinue.tStart = t  # local t and not account for scr refresh
            spaceContinue.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(spaceContinue, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'spaceContinue.started')
            # update status
            spaceContinue.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(spaceContinue.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(spaceContinue.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if spaceContinue.status == STARTED and not waitOnFlip:
            theseKeys = spaceContinue.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _spaceContinue_allKeys.extend(theseKeys)
            if len(_spaceContinue_allKeys):
                spaceContinue.keys = _spaceContinue_allKeys[-1].name  # just the last key pressed
                spaceContinue.rt = _spaceContinue_allKeys[-1].rt
                spaceContinue.duration = _spaceContinue_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # *text_4* updates
        
        # if text_4 is starting this frame...
        if text_4.status == NOT_STARTED and tThisFlip >= 10-frameTolerance:
            # keep track of start time/frame for later
            text_4.frameNStart = frameN  # exact frame index
            text_4.tStart = t  # local t and not account for scr refresh
            text_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_4.started')
            # update status
            text_4.status = STARTED
            text_4.setAutoDraw(True)
        
        # if text_4 is active this frame...
        if text_4.status == STARTED:
            # update params
            pass
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Pauza_Ochi,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Pauza_Ochi.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Pauza_Ochi.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Pauza_Ochi.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Pauza_Ochi" ---
    for thisComponent in Pauza_Ochi.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Pauza_Ochi
    Pauza_Ochi.tStop = globalClock.getTime(format='float')
    Pauza_Ochi.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Pauza_Ochi.stopped', Pauza_Ochi.tStop)
    # check responses
    if spaceContinue.keys in ['', [], None]:  # No response was made
        spaceContinue.keys = None
    thisExp.addData('spaceContinue.keys',spaceContinue.keys)
    if spaceContinue.keys != None:  # we had a response
        thisExp.addData('spaceContinue.rt', spaceContinue.rt)
        thisExp.addData('spaceContinue.duration', spaceContinue.duration)
    thisExp.nextEntry()
    # the Routine "Pauza_Ochi" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "OchiDeschisi" ---
    # create an object to store info about Routine OchiDeschisi
    OchiDeschisi = data.Routine(
        name='OchiDeschisi',
        components=[OchiDeschisiText, BEEP, text_5, key],
    )
    OchiDeschisi.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    BEEP.setSound('A', secs=1, hamming=True)
    BEEP.setVolume(1.0, log=False)
    BEEP.seek(0)
    # create starting attributes for key
    key.keys = []
    key.rt = []
    _key_allKeys = []
    # Run 'Begin Routine' code from code_3
    win.callOnFlip(cytonBoard.insert_marker, 801)
    # store start times for OchiDeschisi
    OchiDeschisi.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    OchiDeschisi.tStart = globalClock.getTime(format='float')
    OchiDeschisi.status = STARTED
    thisExp.addData('OchiDeschisi.started', OchiDeschisi.tStart)
    OchiDeschisi.maxDuration = None
    # keep track of which components have finished
    OchiDeschisiComponents = OchiDeschisi.components
    for thisComponent in OchiDeschisi.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "OchiDeschisi" ---
    thisExp.currentRoutine = OchiDeschisi
    OchiDeschisi.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *OchiDeschisiText* updates
        
        # if OchiDeschisiText is starting this frame...
        if OchiDeschisiText.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            OchiDeschisiText.frameNStart = frameN  # exact frame index
            OchiDeschisiText.tStart = t  # local t and not account for scr refresh
            OchiDeschisiText.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(OchiDeschisiText, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'OchiDeschisiText.started')
            # update status
            OchiDeschisiText.status = STARTED
            OchiDeschisiText.setAutoDraw(True)
        
        # if OchiDeschisiText is active this frame...
        if OchiDeschisiText.status == STARTED:
            # update params
            pass
        
        # if OchiDeschisiText is stopping this frame...
        if OchiDeschisiText.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > OchiDeschisiText.tStartRefresh + 60-frameTolerance:
                # keep track of stop time/frame for later
                OchiDeschisiText.tStop = t  # not accounting for scr refresh
                OchiDeschisiText.tStopRefresh = tThisFlipGlobal  # on global time
                OchiDeschisiText.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'OchiDeschisiText.stopped')
                # update status
                OchiDeschisiText.status = FINISHED
                OchiDeschisiText.setAutoDraw(False)
        
        # *BEEP* updates
        
        # if BEEP is starting this frame...
        if BEEP.status == NOT_STARTED and tThisFlip >= 60-frameTolerance:
            # keep track of start time/frame for later
            BEEP.frameNStart = frameN  # exact frame index
            BEEP.tStart = t  # local t and not account for scr refresh
            BEEP.tStartRefresh = tThisFlipGlobal  # on global time
            # add timestamp to datafile
            thisExp.addData('BEEP.started', tThisFlipGlobal)
            # update status
            BEEP.status = STARTED
            BEEP.play(when=win)  # sync with win flip
        
        # if BEEP is stopping this frame...
        if BEEP.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > BEEP.tStartRefresh + 1-frameTolerance or BEEP.isFinished:
                # keep track of stop time/frame for later
                BEEP.tStop = t  # not accounting for scr refresh
                BEEP.tStopRefresh = tThisFlipGlobal  # on global time
                BEEP.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'BEEP.stopped')
                # update status
                BEEP.status = FINISHED
                BEEP.stop()
        
        # *text_5* updates
        
        # if text_5 is starting this frame...
        if text_5.status == NOT_STARTED and tThisFlip >= 61-frameTolerance:
            # keep track of start time/frame for later
            text_5.frameNStart = frameN  # exact frame index
            text_5.tStart = t  # local t and not account for scr refresh
            text_5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_5, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_5.started')
            # update status
            text_5.status = STARTED
            text_5.setAutoDraw(True)
        
        # if text_5 is active this frame...
        if text_5.status == STARTED:
            # update params
            pass
        
        # *key* updates
        waitOnFlip = False
        
        # if key is starting this frame...
        if key.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            key.frameNStart = frameN  # exact frame index
            key.tStart = t  # local t and not account for scr refresh
            key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key.started')
            # update status
            key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key.status == STARTED and not waitOnFlip:
            theseKeys = key.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_allKeys.extend(theseKeys)
            if len(_key_allKeys):
                key.keys = _key_allKeys[-1].name  # just the last key pressed
                key.rt = _key_allKeys[-1].rt
                key.duration = _key_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=OchiDeschisi,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            OchiDeschisi.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if OchiDeschisi.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in OchiDeschisi.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "OchiDeschisi" ---
    for thisComponent in OchiDeschisi.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for OchiDeschisi
    OchiDeschisi.tStop = globalClock.getTime(format='float')
    OchiDeschisi.tStopRefresh = tThisFlipGlobal
    thisExp.addData('OchiDeschisi.stopped', OchiDeschisi.tStop)
    BEEP.pause()  # ensure sound has stopped at end of Routine
    # check responses
    if key.keys in ['', [], None]:  # No response was made
        key.keys = None
    thisExp.addData('key.keys',key.keys)
    if key.keys != None:  # we had a response
        thisExp.addData('key.rt', key.rt)
        thisExp.addData('key.duration', key.duration)
    # Run 'End Routine' code from code_3
    cytonBoard.insert_marker(802)      
    thisExp.nextEntry()
    # the Routine "OchiDeschisi" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "OchiInchisi" ---
    # create an object to store info about Routine OchiInchisi
    OchiInchisi = data.Routine(
        name='OchiInchisi',
        components=[text_6, sound_1, text_7, key_resp],
    )
    OchiInchisi.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    sound_1.setSound('A', secs=1, hamming=True)
    sound_1.setVolume(1.0, log=False)
    sound_1.seek(0)
    # create starting attributes for key_resp
    key_resp.keys = []
    key_resp.rt = []
    _key_resp_allKeys = []
    # Run 'Begin Routine' code from code_4
    win.callOnFlip(cytonBoard.insert_marker, 811)
    # store start times for OchiInchisi
    OchiInchisi.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    OchiInchisi.tStart = globalClock.getTime(format='float')
    OchiInchisi.status = STARTED
    thisExp.addData('OchiInchisi.started', OchiInchisi.tStart)
    OchiInchisi.maxDuration = None
    # keep track of which components have finished
    OchiInchisiComponents = OchiInchisi.components
    for thisComponent in OchiInchisi.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "OchiInchisi" ---
    thisExp.currentRoutine = OchiInchisi
    OchiInchisi.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_6* updates
        
        # if text_6 is starting this frame...
        if text_6.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_6.frameNStart = frameN  # exact frame index
            text_6.tStart = t  # local t and not account for scr refresh
            text_6.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_6, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_6.started')
            # update status
            text_6.status = STARTED
            text_6.setAutoDraw(True)
        
        # if text_6 is active this frame...
        if text_6.status == STARTED:
            # update params
            pass
        
        # if text_6 is stopping this frame...
        if text_6.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_6.tStartRefresh + 1-frameTolerance:
                # keep track of stop time/frame for later
                text_6.tStop = t  # not accounting for scr refresh
                text_6.tStopRefresh = tThisFlipGlobal  # on global time
                text_6.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_6.stopped')
                # update status
                text_6.status = FINISHED
                text_6.setAutoDraw(False)
        
        # *sound_1* updates
        
        # if sound_1 is starting this frame...
        if sound_1.status == NOT_STARTED and tThisFlip >= 61-frameTolerance:
            # keep track of start time/frame for later
            sound_1.frameNStart = frameN  # exact frame index
            sound_1.tStart = t  # local t and not account for scr refresh
            sound_1.tStartRefresh = tThisFlipGlobal  # on global time
            # add timestamp to datafile
            thisExp.addData('sound_1.started', tThisFlipGlobal)
            # update status
            sound_1.status = STARTED
            sound_1.play(when=win)  # sync with win flip
        
        # if sound_1 is stopping this frame...
        if sound_1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > sound_1.tStartRefresh + 1-frameTolerance or sound_1.isFinished:
                # keep track of stop time/frame for later
                sound_1.tStop = t  # not accounting for scr refresh
                sound_1.tStopRefresh = tThisFlipGlobal  # on global time
                sound_1.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'sound_1.stopped')
                # update status
                sound_1.status = FINISHED
                sound_1.stop()
        
        # *text_7* updates
        
        # if text_7 is starting this frame...
        if text_7.status == NOT_STARTED and tThisFlip >= 62-frameTolerance:
            # keep track of start time/frame for later
            text_7.frameNStart = frameN  # exact frame index
            text_7.tStart = t  # local t and not account for scr refresh
            text_7.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_7, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_7.started')
            # update status
            text_7.status = STARTED
            text_7.setAutoDraw(True)
        
        # if text_7 is active this frame...
        if text_7.status == STARTED:
            # update params
            pass
        
        # *key_resp* updates
        waitOnFlip = False
        
        # if key_resp is starting this frame...
        if key_resp.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            key_resp.frameNStart = frameN  # exact frame index
            key_resp.tStart = t  # local t and not account for scr refresh
            key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp.started')
            # update status
            key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp.status == STARTED and not waitOnFlip:
            theseKeys = key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_allKeys.extend(theseKeys)
            if len(_key_resp_allKeys):
                key_resp.keys = _key_resp_allKeys[-1].name  # just the last key pressed
                key_resp.rt = _key_resp_allKeys[-1].rt
                key_resp.duration = _key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=OchiInchisi,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            OchiInchisi.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if OchiInchisi.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in OchiInchisi.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "OchiInchisi" ---
    for thisComponent in OchiInchisi.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for OchiInchisi
    OchiInchisi.tStop = globalClock.getTime(format='float')
    OchiInchisi.tStopRefresh = tThisFlipGlobal
    thisExp.addData('OchiInchisi.stopped', OchiInchisi.tStop)
    sound_1.pause()  # ensure sound has stopped at end of Routine
    # check responses
    if key_resp.keys in ['', [], None]:  # No response was made
        key_resp.keys = None
    thisExp.addData('key_resp.keys',key_resp.keys)
    if key_resp.keys != None:  # we had a response
        thisExp.addData('key_resp.rt', key_resp.rt)
        thisExp.addData('key_resp.duration', key_resp.duration)
    # Run 'End Routine' code from code_4
    cytonBoard.insert_marker(812)    
    thisExp.nextEntry()
    # the Routine "OchiInchisi" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "calibrareFlash" ---
    # create an object to store info about Routine calibrareFlash
    calibrareFlash = data.Routine(
        name='calibrareFlash',
        components=[text_8],
    )
    calibrareFlash.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for calibrareFlash
    calibrareFlash.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    calibrareFlash.tStart = globalClock.getTime(format='float')
    calibrareFlash.status = STARTED
    thisExp.addData('calibrareFlash.started', calibrareFlash.tStart)
    calibrareFlash.maxDuration = None
    # keep track of which components have finished
    calibrareFlashComponents = calibrareFlash.components
    for thisComponent in calibrareFlash.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "calibrareFlash" ---
    thisExp.currentRoutine = calibrareFlash
    calibrareFlash.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 2.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from code_5
        #calibrare flash ftdd
        if (frameN // 30) % 2 == 0:
            square.draw()
        
        # *text_8* updates
        
        # if text_8 is starting this frame...
        if text_8.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_8.frameNStart = frameN  # exact frame index
            text_8.tStart = t  # local t and not account for scr refresh
            text_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_8, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_8.started')
            # update status
            text_8.status = STARTED
            text_8.setAutoDraw(True)
        
        # if text_8 is active this frame...
        if text_8.status == STARTED:
            # update params
            pass
        
        # if text_8 is stopping this frame...
        if text_8.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_8.tStartRefresh + 2-frameTolerance:
                # keep track of stop time/frame for later
                text_8.tStop = t  # not accounting for scr refresh
                text_8.tStopRefresh = tThisFlipGlobal  # on global time
                text_8.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_8.stopped')
                # update status
                text_8.status = FINISHED
                text_8.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=calibrareFlash,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            calibrareFlash.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if calibrareFlash.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in calibrareFlash.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "calibrareFlash" ---
    for thisComponent in calibrareFlash.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for calibrareFlash
    calibrareFlash.tStop = globalClock.getTime(format='float')
    calibrareFlash.tStopRefresh = tThisFlipGlobal
    thisExp.addData('calibrareFlash.stopped', calibrareFlash.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if calibrareFlash.maxDurationReached:
        routineTimer.addTime(-calibrareFlash.maxDuration)
    elif calibrareFlash.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-2.000000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    SentenceLoop = data.TrialHandler2(
        name='SentenceLoop',
        nReps=2, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(
        'roblimp_6435.csv', 
        selection='0:200'
    )
    , 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(SentenceLoop)  # add the loop to the experiment
    thisSentenceLoop = SentenceLoop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisSentenceLoop.rgb)
    if thisSentenceLoop != None:
        for paramName in thisSentenceLoop:
            globals()[paramName] = thisSentenceLoop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisSentenceLoop in SentenceLoop:
        SentenceLoop.status = STARTED
        if hasattr(thisSentenceLoop, 'status'):
            thisSentenceLoop.status = STARTED
        currentLoop = SentenceLoop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisSentenceLoop.rgb)
        if thisSentenceLoop != None:
            for paramName in thisSentenceLoop:
                globals()[paramName] = thisSentenceLoop[paramName]
        
        # --- Prepare to start Routine "trainSentences" ---
        # create an object to store info about Routine trainSentences
        trainSentences = data.Routine(
            name='trainSentences',
            components=[calibrationText],
        )
        trainSentences.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from codeWords
        currentProp = propozitii[SentenceLoop.thisN]
        
        idd = currentProp['idd']
        versiune = currentProp['versiune']
        jumatate = 1 if SentenceLoop.thisN < len(rows) else 2
        
        
        row = rows[idd]
        sentence = row['sentence_good'] if versiune == 'corect' else row['sentence_bad']
        words = str(sentence).strip().split()
        
        markerProp = (100000 if versiune == "corect" else 200000) + idd + 1
        
        thisExp.addData("item_idx", idd)
        thisExp.addData("versiune", versiune)
        thisExp.addData("jumatate", jumatate)
        thisExp.addData("prop_afisata", sentence)
        thisExp.addData("nr_cuvinte", len(words))
        thisExp.addData("marker_prop", markerProp)
        
        win.callOnFlip(cytonBoard.insert_marker, markerProp)
        # store start times for trainSentences
        trainSentences.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        trainSentences.tStart = globalClock.getTime(format='float')
        trainSentences.status = STARTED
        thisExp.addData('trainSentences.started', trainSentences.tStart)
        trainSentences.maxDuration = None
        # keep track of which components have finished
        trainSentencesComponents = trainSentences.components
        for thisComponent in trainSentences.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "trainSentences" ---
        thisExp.currentRoutine = trainSentences
        trainSentences.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # if trial has changed, end Routine now
            if hasattr(thisSentenceLoop, 'status') and thisSentenceLoop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *calibrationText* updates
            
            # if calibrationText is starting this frame...
            if calibrationText.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                calibrationText.frameNStart = frameN  # exact frame index
                calibrationText.tStart = t  # local t and not account for scr refresh
                calibrationText.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(calibrationText, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'calibrationText.started')
                # update status
                calibrationText.status = STARTED
                calibrationText.setAutoDraw(True)
            
            # if calibrationText is active this frame...
            if calibrationText.status == STARTED:
                # update params
                pass
            
            # if calibrationText is stopping this frame...
            if calibrationText.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > calibrationText.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    calibrationText.tStop = t  # not accounting for scr refresh
                    calibrationText.tStopRefresh = tThisFlipGlobal  # on global time
                    calibrationText.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'calibrationText.stopped')
                    # update status
                    calibrationText.status = FINISHED
                    calibrationText.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=trainSentences,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                trainSentences.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if trainSentences.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in trainSentences.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "trainSentences" ---
        for thisComponent in trainSentences.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for trainSentences
        trainSentences.tStop = globalClock.getTime(format='float')
        trainSentences.tStopRefresh = tThisFlipGlobal
        thisExp.addData('trainSentences.stopped', trainSentences.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if trainSentences.maxDurationReached:
            routineTimer.addTime(-trainSentences.maxDuration)
        elif trainSentences.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        
        # set up handler to look after randomisation of conditions etc
        wordLoop = data.TrialHandler2(
            name='wordLoop',
            nReps=len(words), 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=[None], 
            seed=None, 
            isTrials=False, 
        )
        thisExp.addLoop(wordLoop)  # add the loop to the experiment
        thisWordLoop = wordLoop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisWordLoop.rgb)
        if thisWordLoop != None:
            for paramName in thisWordLoop:
                globals()[paramName] = thisWordLoop[paramName]
        
        for thisWordLoop in wordLoop:
            wordLoop.status = STARTED
            if hasattr(thisWordLoop, 'status'):
                thisWordLoop.status = STARTED
            currentLoop = wordLoop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            # abbreviate parameter names if possible (e.g. rgb = thisWordLoop.rgb)
            if thisWordLoop != None:
                for paramName in thisWordLoop:
                    globals()[paramName] = thisWordLoop[paramName]
            
            # --- Prepare to start Routine "trailCuvinte" ---
            # create an object to store info about Routine trailCuvinte
            trailCuvinte = data.Routine(
                name='trailCuvinte',
                components=[textCuvant],
            )
            trailCuvinte.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            textCuvant.setText(words[wordLoop.thisN])
            # store start times for trailCuvinte
            trailCuvinte.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            trailCuvinte.tStart = globalClock.getTime(format='float')
            trailCuvinte.status = STARTED
            thisExp.addData('trailCuvinte.started', trailCuvinte.tStart)
            trailCuvinte.maxDuration = None
            # keep track of which components have finished
            trailCuvinteComponents = trailCuvinte.components
            for thisComponent in trailCuvinte.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "trailCuvinte" ---
            thisExp.currentRoutine = trailCuvinte
            trailCuvinte.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 0.3:
                # if trial has changed, end Routine now
                if hasattr(thisWordLoop, 'status') and thisWordLoop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *textCuvant* updates
                
                # if textCuvant is starting this frame...
                if textCuvant.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    textCuvant.frameNStart = frameN  # exact frame index
                    textCuvant.tStart = t  # local t and not account for scr refresh
                    textCuvant.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(textCuvant, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'textCuvant.started')
                    # update status
                    textCuvant.status = STARTED
                    textCuvant.setAutoDraw(True)
                
                # if textCuvant is active this frame...
                if textCuvant.status == STARTED:
                    # update params
                    pass
                
                # if textCuvant is stopping this frame...
                if textCuvant.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > textCuvant.tStartRefresh + 0.3-frameTolerance:
                        # keep track of stop time/frame for later
                        textCuvant.tStop = t  # not accounting for scr refresh
                        textCuvant.tStopRefresh = tThisFlipGlobal  # on global time
                        textCuvant.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'textCuvant.stopped')
                        # update status
                        textCuvant.status = FINISHED
                        textCuvant.setAutoDraw(False)
                # Run 'Each Frame' code from codeRectangle
                if frameN < nrFrames:  # patratul apare pentru ~50 ms
                    square.draw()
                    
                #markere pentru cuvinte
                if frameN == 0:
                    baseCuvant = 100 if versiune == "corect" else 200
                    m = baseCuvant + wordLoop.thisN + 1
                    win.callOnFlip(cytonBoard.insert_marker, m)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=trailCuvinte,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    trailCuvinte.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if trailCuvinte.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in trailCuvinte.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "trailCuvinte" ---
            for thisComponent in trailCuvinte.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for trailCuvinte
            trailCuvinte.tStop = globalClock.getTime(format='float')
            trailCuvinte.tStopRefresh = tThisFlipGlobal
            thisExp.addData('trailCuvinte.stopped', trailCuvinte.tStop)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if trailCuvinte.maxDurationReached:
                routineTimer.addTime(-trailCuvinte.maxDuration)
            elif trailCuvinte.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-0.300000)
            
            # --- Prepare to start Routine "blank200" ---
            # create an object to store info about Routine blank200
            blank200 = data.Routine(
                name='blank200',
                components=[text2],
            )
            blank200.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # store start times for blank200
            blank200.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            blank200.tStart = globalClock.getTime(format='float')
            blank200.status = STARTED
            thisExp.addData('blank200.started', blank200.tStart)
            blank200.maxDuration = None
            # keep track of which components have finished
            blank200Components = blank200.components
            for thisComponent in blank200.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "blank200" ---
            thisExp.currentRoutine = blank200
            blank200.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 0.2:
                # if trial has changed, end Routine now
                if hasattr(thisWordLoop, 'status') and thisWordLoop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *text2* updates
                
                # if text2 is starting this frame...
                if text2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    text2.frameNStart = frameN  # exact frame index
                    text2.tStart = t  # local t and not account for scr refresh
                    text2.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(text2, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text2.started')
                    # update status
                    text2.status = STARTED
                    text2.setAutoDraw(True)
                
                # if text2 is active this frame...
                if text2.status == STARTED:
                    # update params
                    pass
                
                # if text2 is stopping this frame...
                if text2.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > text2.tStartRefresh + 0.2-frameTolerance:
                        # keep track of stop time/frame for later
                        text2.tStop = t  # not accounting for scr refresh
                        text2.tStopRefresh = tThisFlipGlobal  # on global time
                        text2.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'text2.stopped')
                        # update status
                        text2.status = FINISHED
                        text2.setAutoDraw(False)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=blank200,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    blank200.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if blank200.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in blank200.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "blank200" ---
            for thisComponent in blank200.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for blank200
            blank200.tStop = globalClock.getTime(format='float')
            blank200.tStopRefresh = tThisFlipGlobal
            thisExp.addData('blank200.stopped', blank200.tStop)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if blank200.maxDurationReached:
                routineTimer.addTime(-blank200.maxDuration)
            elif blank200.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-0.200000)
            # mark thisWordLoop as finished
            if hasattr(thisWordLoop, 'status'):
                thisWordLoop.status = FINISHED
            # if awaiting a pause, pause now
            if wordLoop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                wordLoop.status = STARTED
        # completed len(words) repeats of 'wordLoop'
        wordLoop.status = FINISHED
        
        
        # --- Prepare to start Routine "blank500" ---
        # create an object to store info about Routine blank500
        blank500 = data.Routine(
            name='blank500',
            components=[textBlank500],
        )
        blank500.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for blank500
        blank500.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        blank500.tStart = globalClock.getTime(format='float')
        blank500.status = STARTED
        thisExp.addData('blank500.started', blank500.tStart)
        blank500.maxDuration = None
        # keep track of which components have finished
        blank500Components = blank500.components
        for thisComponent in blank500.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "blank500" ---
        thisExp.currentRoutine = blank500
        blank500.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # if trial has changed, end Routine now
            if hasattr(thisSentenceLoop, 'status') and thisSentenceLoop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *textBlank500* updates
            
            # if textBlank500 is starting this frame...
            if textBlank500.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                textBlank500.frameNStart = frameN  # exact frame index
                textBlank500.tStart = t  # local t and not account for scr refresh
                textBlank500.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(textBlank500, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'textBlank500.started')
                # update status
                textBlank500.status = STARTED
                textBlank500.setAutoDraw(True)
            
            # if textBlank500 is active this frame...
            if textBlank500.status == STARTED:
                # update params
                pass
            
            # if textBlank500 is stopping this frame...
            if textBlank500.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > textBlank500.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    textBlank500.tStop = t  # not accounting for scr refresh
                    textBlank500.tStopRefresh = tThisFlipGlobal  # on global time
                    textBlank500.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'textBlank500.stopped')
                    # update status
                    textBlank500.status = FINISHED
                    textBlank500.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=blank500,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                blank500.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if blank500.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in blank500.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "blank500" ---
        for thisComponent in blank500.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for blank500
        blank500.tStop = globalClock.getTime(format='float')
        blank500.tStopRefresh = tThisFlipGlobal
        thisExp.addData('blank500.stopped', blank500.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if blank500.maxDurationReached:
            routineTimer.addTime(-blank500.maxDuration)
        elif blank500.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        
        # --- Prepare to start Routine "Feedback" ---
        # create an object to store info about Routine Feedback
        Feedback = data.Routine(
            name='Feedback',
            components=[text, buttonProp1, buttonProp2],
        )
        Feedback.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        buttonProp1.setText('DA')
        # reset buttonProp1 to account for continued clicks & clear times on/off
        buttonProp1.reset()
        buttonProp2.setText('NU')
        # reset buttonProp2 to account for continued clicks & clear times on/off
        buttonProp2.reset()
        # store start times for Feedback
        Feedback.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Feedback.tStart = globalClock.getTime(format='float')
        Feedback.status = STARTED
        thisExp.addData('Feedback.started', Feedback.tStart)
        Feedback.maxDuration = None
        # keep track of which components have finished
        FeedbackComponents = Feedback.components
        for thisComponent in Feedback.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Feedback" ---
        thisExp.currentRoutine = Feedback
        Feedback.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisSentenceLoop, 'status') and thisSentenceLoop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text* updates
            
            # if text is starting this frame...
            if text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text.frameNStart = frameN  # exact frame index
                text.tStart = t  # local t and not account for scr refresh
                text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text.started')
                # update status
                text.status = STARTED
                text.setAutoDraw(True)
            
            # if text is active this frame...
            if text.status == STARTED:
                # update params
                pass
            
            # if text is stopping this frame...
            if text.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    text.tStop = t  # not accounting for scr refresh
                    text.tStopRefresh = tThisFlipGlobal  # on global time
                    text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text.stopped')
                    # update status
                    text.status = FINISHED
                    text.setAutoDraw(False)
            # *buttonProp1* updates
            
            # if buttonProp1 is starting this frame...
            if buttonProp1.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
                # keep track of start time/frame for later
                buttonProp1.frameNStart = frameN  # exact frame index
                buttonProp1.tStart = t  # local t and not account for scr refresh
                buttonProp1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(buttonProp1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'buttonProp1.started')
                # update status
                buttonProp1.status = STARTED
                win.callOnFlip(buttonProp1.buttonClock.reset)
                buttonProp1.setAutoDraw(True)
            
            # if buttonProp1 is active this frame...
            if buttonProp1.status == STARTED:
                # update params
                pass
                # check whether buttonProp1 has been pressed
                if buttonProp1.isClicked:
                    if not buttonProp1.wasClicked:
                        # if this is a new click, store time of first click and clicked until
                        buttonProp1.timesOn.append(buttonProp1.buttonClock.getTime())
                        buttonProp1.timesOff.append(buttonProp1.buttonClock.getTime())
                    elif len(buttonProp1.timesOff):
                        # if click is continuing from last frame, update time of clicked until
                        buttonProp1.timesOff[-1] = buttonProp1.buttonClock.getTime()
                    if not buttonProp1.wasClicked:
                        # end routine when buttonProp1 is clicked
                        continueRoutine = False
                    if not buttonProp1.wasClicked:
                        # run callback code when buttonProp1 is clicked
                        pass
            # take note of whether buttonProp1 was clicked, so that next frame we know if clicks are new
            buttonProp1.wasClicked = buttonProp1.isClicked and buttonProp1.status == STARTED
            # *buttonProp2* updates
            
            # if buttonProp2 is starting this frame...
            if buttonProp2.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
                # keep track of start time/frame for later
                buttonProp2.frameNStart = frameN  # exact frame index
                buttonProp2.tStart = t  # local t and not account for scr refresh
                buttonProp2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(buttonProp2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'buttonProp2.started')
                # update status
                buttonProp2.status = STARTED
                win.callOnFlip(buttonProp2.buttonClock.reset)
                buttonProp2.setAutoDraw(True)
            
            # if buttonProp2 is active this frame...
            if buttonProp2.status == STARTED:
                # update params
                pass
                # check whether buttonProp2 has been pressed
                if buttonProp2.isClicked:
                    if not buttonProp2.wasClicked:
                        # if this is a new click, store time of first click and clicked until
                        buttonProp2.timesOn.append(buttonProp2.buttonClock.getTime())
                        buttonProp2.timesOff.append(buttonProp2.buttonClock.getTime())
                    elif len(buttonProp2.timesOff):
                        # if click is continuing from last frame, update time of clicked until
                        buttonProp2.timesOff[-1] = buttonProp2.buttonClock.getTime()
                    if not buttonProp2.wasClicked:
                        # end routine when buttonProp2 is clicked
                        continueRoutine = False
                    if not buttonProp2.wasClicked:
                        # run callback code when buttonProp2 is clicked
                        pass
            # take note of whether buttonProp2 was clicked, so that next frame we know if clicks are new
            buttonProp2.wasClicked = buttonProp2.isClicked and buttonProp2.status == STARTED
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Feedback,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                Feedback.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if Feedback.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in Feedback.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Feedback" ---
        for thisComponent in Feedback.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Feedback
        Feedback.tStop = globalClock.getTime(format='float')
        Feedback.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Feedback.stopped', Feedback.tStop)
        SentenceLoop.addData('buttonProp1.numClicks', buttonProp1.numClicks)
        if buttonProp1.numClicks:
           SentenceLoop.addData('buttonProp1.timesOn', buttonProp1.timesOn[0])
           SentenceLoop.addData('buttonProp1.timesOff', buttonProp1.timesOff[0])
        else:
           SentenceLoop.addData('buttonProp1.timesOn', "")
           SentenceLoop.addData('buttonProp1.timesOff', "")
        SentenceLoop.addData('buttonProp2.numClicks', buttonProp2.numClicks)
        if buttonProp2.numClicks:
           SentenceLoop.addData('buttonProp2.timesOn', buttonProp2.timesOn)
           SentenceLoop.addData('buttonProp2.timesOff', buttonProp2.timesOff)
        else:
           SentenceLoop.addData('buttonProp2.timesOn', "")
           SentenceLoop.addData('buttonProp2.timesOff', "")
        # Run 'End Routine' code from code_2
        raspuns = "DA" if buttonProp1.numClicks > 0 else "NU"
        corect = (raspuns == "DA") == (versiune == "corect")
        thisExp.addData("raspuns", raspuns)
        thisExp.addData("raspuns_corect", corect)
        # the Routine "Feedback" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "PauseScreen" ---
        # create an object to store info about Routine PauseScreen
        PauseScreen = data.Routine(
            name='PauseScreen',
            components=[keyPause, textPauseScreen],
        )
        PauseScreen.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # create starting attributes for keyPause
        keyPause.keys = []
        keyPause.rt = []
        _keyPause_allKeys = []
        # Run 'Begin Routine' code from code
        if SentenceLoop.thisN == len(rows) - 1:
            textPauseScreen.setText('Ai terminat prima jumătate.\n[IMPORTANT] Cheama-ne in camera pentru a verifica echipamentul.\n\nApasa [SPACE] cand ti s-a dat okey-ul.')
        elif (SentenceLoop.thisN + 1) % 100 == 0 and SentenceLoop.thisN < 2*len(rows) - 1:
            textPauseScreen.setText('Pauza scurta.\nNe poti chema in camera pentru a verifica echipamentul.\n\nApasa [SPACE] cand esti gata.')
        else:
            textPauseScreen.setText('Press [SPACE] to continue.')
        # store start times for PauseScreen
        PauseScreen.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        PauseScreen.tStart = globalClock.getTime(format='float')
        PauseScreen.status = STARTED
        thisExp.addData('PauseScreen.started', PauseScreen.tStart)
        PauseScreen.maxDuration = None
        # keep track of which components have finished
        PauseScreenComponents = PauseScreen.components
        for thisComponent in PauseScreen.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "PauseScreen" ---
        thisExp.currentRoutine = PauseScreen
        PauseScreen.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisSentenceLoop, 'status') and thisSentenceLoop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *keyPause* updates
            waitOnFlip = False
            
            # if keyPause is starting this frame...
            if keyPause.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                keyPause.frameNStart = frameN  # exact frame index
                keyPause.tStart = t  # local t and not account for scr refresh
                keyPause.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(keyPause, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'keyPause.started')
                # update status
                keyPause.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(keyPause.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(keyPause.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if keyPause.status == STARTED and not waitOnFlip:
                theseKeys = keyPause.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _keyPause_allKeys.extend(theseKeys)
                if len(_keyPause_allKeys):
                    keyPause.keys = _keyPause_allKeys[-1].name  # just the last key pressed
                    keyPause.rt = _keyPause_allKeys[-1].rt
                    keyPause.duration = _keyPause_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # *textPauseScreen* updates
            
            # if textPauseScreen is starting this frame...
            if textPauseScreen.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                textPauseScreen.frameNStart = frameN  # exact frame index
                textPauseScreen.tStart = t  # local t and not account for scr refresh
                textPauseScreen.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(textPauseScreen, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'textPauseScreen.started')
                # update status
                textPauseScreen.status = STARTED
                textPauseScreen.setAutoDraw(True)
            
            # if textPauseScreen is active this frame...
            if textPauseScreen.status == STARTED:
                # update params
                pass
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=PauseScreen,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                PauseScreen.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if PauseScreen.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in PauseScreen.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "PauseScreen" ---
        for thisComponent in PauseScreen.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for PauseScreen
        PauseScreen.tStop = globalClock.getTime(format='float')
        PauseScreen.tStopRefresh = tThisFlipGlobal
        thisExp.addData('PauseScreen.stopped', PauseScreen.tStop)
        # check responses
        if keyPause.keys in ['', [], None]:  # No response was made
            keyPause.keys = None
        SentenceLoop.addData('keyPause.keys',keyPause.keys)
        if keyPause.keys != None:  # we had a response
            SentenceLoop.addData('keyPause.rt', keyPause.rt)
            SentenceLoop.addData('keyPause.duration', keyPause.duration)
        # Run 'End Routine' code from code
        dataEEG = cytonBoard.get_board_data()
        if dataEEG.shape[1] > 0:
            DataFilter.write_file(dataEEG, eegFile, "a")
        # the Routine "PauseScreen" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisSentenceLoop as finished
        if hasattr(thisSentenceLoop, 'status'):
            thisSentenceLoop.status = FINISHED
        # if awaiting a pause, pause now
        if SentenceLoop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            SentenceLoop.status = STARTED
        thisExp.nextEntry()
        
    # completed 2 repeats of 'SentenceLoop'
    SentenceLoop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    # get names of stimulus parameters
    if SentenceLoop.trialList in ([], [None], None):
        params = []
    else:
        params = SentenceLoop.trialList[0].keys()
    # save data for this loop
    SentenceLoop.saveAsExcel(filename + '.xlsx', sheetName='SentenceLoop',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    SentenceLoop.saveAsText(filename + '_SentenceLoop.csv', delim=',',
        stimOut=params,
        dataOut=['n','all_mean','all_std', 'all_raw'])
    
    # --- Prepare to start Routine "GoodByeScreen" ---
    # create an object to store info about Routine GoodByeScreen
    GoodByeScreen = data.Routine(
        name='GoodByeScreen',
        components=[textGoodBye, keyGoodBye],
    )
    GoodByeScreen.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for keyGoodBye
    keyGoodBye.keys = []
    keyGoodBye.rt = []
    _keyGoodBye_allKeys = []
    # store start times for GoodByeScreen
    GoodByeScreen.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    GoodByeScreen.tStart = globalClock.getTime(format='float')
    GoodByeScreen.status = STARTED
    thisExp.addData('GoodByeScreen.started', GoodByeScreen.tStart)
    GoodByeScreen.maxDuration = None
    # keep track of which components have finished
    GoodByeScreenComponents = GoodByeScreen.components
    for thisComponent in GoodByeScreen.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "GoodByeScreen" ---
    thisExp.currentRoutine = GoodByeScreen
    GoodByeScreen.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 20.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *textGoodBye* updates
        
        # if textGoodBye is starting this frame...
        if textGoodBye.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            textGoodBye.frameNStart = frameN  # exact frame index
            textGoodBye.tStart = t  # local t and not account for scr refresh
            textGoodBye.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(textGoodBye, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'textGoodBye.started')
            # update status
            textGoodBye.status = STARTED
            textGoodBye.setAutoDraw(True)
        
        # if textGoodBye is active this frame...
        if textGoodBye.status == STARTED:
            # update params
            pass
        
        # if textGoodBye is stopping this frame...
        if textGoodBye.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > textGoodBye.tStartRefresh + 2-frameTolerance:
                # keep track of stop time/frame for later
                textGoodBye.tStop = t  # not accounting for scr refresh
                textGoodBye.tStopRefresh = tThisFlipGlobal  # on global time
                textGoodBye.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'textGoodBye.stopped')
                # update status
                textGoodBye.status = FINISHED
                textGoodBye.setAutoDraw(False)
        
        # *keyGoodBye* updates
        waitOnFlip = False
        
        # if keyGoodBye is starting this frame...
        if keyGoodBye.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            keyGoodBye.frameNStart = frameN  # exact frame index
            keyGoodBye.tStart = t  # local t and not account for scr refresh
            keyGoodBye.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(keyGoodBye, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'keyGoodBye.started')
            # update status
            keyGoodBye.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(keyGoodBye.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(keyGoodBye.clearEvents, eventType='keyboard')  # clear events on next screen flip
        
        # if keyGoodBye is stopping this frame...
        if keyGoodBye.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > keyGoodBye.tStartRefresh + 20-frameTolerance:
                # keep track of stop time/frame for later
                keyGoodBye.tStop = t  # not accounting for scr refresh
                keyGoodBye.tStopRefresh = tThisFlipGlobal  # on global time
                keyGoodBye.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'keyGoodBye.stopped')
                # update status
                keyGoodBye.status = FINISHED
                keyGoodBye.status = FINISHED
        if keyGoodBye.status == STARTED and not waitOnFlip:
            theseKeys = keyGoodBye.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _keyGoodBye_allKeys.extend(theseKeys)
            if len(_keyGoodBye_allKeys):
                keyGoodBye.keys = _keyGoodBye_allKeys[-1].name  # just the last key pressed
                keyGoodBye.rt = _keyGoodBye_allKeys[-1].rt
                keyGoodBye.duration = _keyGoodBye_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=GoodByeScreen,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            GoodByeScreen.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if GoodByeScreen.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in GoodByeScreen.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "GoodByeScreen" ---
    for thisComponent in GoodByeScreen.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for GoodByeScreen
    GoodByeScreen.tStop = globalClock.getTime(format='float')
    GoodByeScreen.tStopRefresh = tThisFlipGlobal
    thisExp.addData('GoodByeScreen.stopped', GoodByeScreen.tStop)
    # check responses
    if keyGoodBye.keys in ['', [], None]:  # No response was made
        keyGoodBye.keys = None
    thisExp.addData('keyGoodBye.keys',keyGoodBye.keys)
    if keyGoodBye.keys != None:  # we had a response
        thisExp.addData('keyGoodBye.rt', keyGoodBye.rt)
        thisExp.addData('keyGoodBye.duration', keyGoodBye.duration)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if GoodByeScreen.maxDurationReached:
        routineTimer.addTime(-GoodByeScreen.maxDuration)
    elif GoodByeScreen.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-20.000000)
    thisExp.nextEntry()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
