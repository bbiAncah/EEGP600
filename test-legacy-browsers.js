/************* 
 * Test *
 *************/


// store info about the experiment session:
let expName = 'test';  // from the Builder filename that created this script
let expInfo = {
    'participant': `${util.pad(Number.parseFloat(util.randint(0, 999999)).toFixed(0), 6)}`,
    'session': '001',
    'name': '""',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: false,
  color: new util.Color((-1.0000, -1.0000, -1.0000)),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(WelcomeScreenRoutineBegin());
flowScheduler.add(WelcomeScreenRoutineEachFrame());
flowScheduler.add(WelcomeScreenRoutineEnd());
flowScheduler.add(blank500RoutineBegin());
flowScheduler.add(blank500RoutineEachFrame());
flowScheduler.add(blank500RoutineEnd());
const SentenceLoopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(SentenceLoopLoopBegin(SentenceLoopLoopScheduler));
flowScheduler.add(SentenceLoopLoopScheduler);
flowScheduler.add(SentenceLoopLoopEnd);



flowScheduler.add(GoodByeScreenRoutineBegin());
flowScheduler.add(GoodByeScreenRoutineEachFrame());
flowScheduler.add(GoodByeScreenRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'test.xlsx', 'path': 'test.xlsx'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.INFO);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2026.2.5';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + ((((("data/" + expInfo["participant"]) + "_") + expName) + "_") + expInfo["date"]));
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var WelcomeScreenClock;
var textWelcomeMessage;
var textWelcomeMessage2;
var textWelcomePressSpace;
var keyWelcome;
var blank500Clock;
var textBlank500;
var trialClock;
var calibrationText;
var GoodByeScreenClock;
var textGoodBye;
var keyGoodBye;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "WelcomeScreen"
  WelcomeScreenClock = new util.Clock();
  textWelcomeMessage = new visual.TextStim({
    win: psychoJS.window,
    name: 'textWelcomeMessage',
    text: 'Welcome to our EEG experiment.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color((1.0000, 1.0000, 1.0000)),  opacity: undefined,
    depth: 0.0 
  });
  
  textWelcomeMessage2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'textWelcomeMessage2',
    text: 'We hope you have fun :D',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color((1.0000, 1.0000, 1.0000)),  opacity: undefined,
    depth: -1.0 
  });
  
  textWelcomePressSpace = new visual.TextStim({
    win: psychoJS.window,
    name: 'textWelcomePressSpace',
    text: 'Press SPACE to start',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  keyWelcome = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "blank500"
  blank500Clock = new util.Clock();
  textBlank500 = new visual.TextStim({
    win: psychoJS.window,
    name: 'textBlank500',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "trial"
  trialClock = new util.Clock();
  calibrationText = new visual.TextStim({
    win: psychoJS.window,
    name: 'calibrationText',
    text: '+',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.3,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Run 'Begin Experiment' code from codeRectangle
  /* Syntax Error: Fix Python code */
  // Initialize components for Routine "GoodByeScreen"
  GoodByeScreenClock = new util.Clock();
  textGoodBye = new visual.TextStim({
    win: psychoJS.window,
    name: 'textGoodBye',
    text: 'Thank you for your time!\n\nPress SPACE to end the session.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  keyGoodBye = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var WelcomeScreenMaxDurationReached;
var _keyWelcome_allKeys;
var WelcomeScreenMaxDuration;
var WelcomeScreenComponents;
function WelcomeScreenRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'WelcomeScreen' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    WelcomeScreenClock.reset();
    routineTimer.reset();
    WelcomeScreenMaxDurationReached = false;
    // update component parameters for each repeat
    keyWelcome.keys = undefined;
    keyWelcome.rt = undefined;
    _keyWelcome_allKeys = [];
    psychoJS.experiment.addData('WelcomeScreen.started', globalClock.getTime());
    WelcomeScreenMaxDuration = null
    // keep track of which components have finished
    WelcomeScreenComponents = [];
    WelcomeScreenComponents.push(textWelcomeMessage);
    WelcomeScreenComponents.push(textWelcomeMessage2);
    WelcomeScreenComponents.push(textWelcomePressSpace);
    WelcomeScreenComponents.push(keyWelcome);
    
    WelcomeScreenComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function WelcomeScreenRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'WelcomeScreen' ---
    // get current time
    t = WelcomeScreenClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *textWelcomeMessage* updates
    if (t >= 0 && textWelcomeMessage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      textWelcomeMessage.tStart = t;  // (not accounting for frame time here)
      textWelcomeMessage.frameNStart = frameN;  // exact frame index
      
      textWelcomeMessage.setAutoDraw(true);
    }
    
    
    // if textWelcomeMessage is active this frame...
    if (textWelcomeMessage.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (textWelcomeMessage.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      textWelcomeMessage.tStop = t;  // not accounting for scr refresh
      textWelcomeMessage.frameNStop = frameN;  // exact frame index
      // update status
      textWelcomeMessage.status = PsychoJS.Status.FINISHED;
      textWelcomeMessage.setAutoDraw(false);
    }
    
    
    // *textWelcomeMessage2* updates
    if (t >= 2.0 && textWelcomeMessage2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      textWelcomeMessage2.tStart = t;  // (not accounting for frame time here)
      textWelcomeMessage2.frameNStart = frameN;  // exact frame index
      
      textWelcomeMessage2.setAutoDraw(true);
    }
    
    
    // if textWelcomeMessage2 is active this frame...
    if (textWelcomeMessage2.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 2.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (textWelcomeMessage2.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      textWelcomeMessage2.tStop = t;  // not accounting for scr refresh
      textWelcomeMessage2.frameNStop = frameN;  // exact frame index
      // update status
      textWelcomeMessage2.status = PsychoJS.Status.FINISHED;
      textWelcomeMessage2.setAutoDraw(false);
    }
    
    
    // *textWelcomePressSpace* updates
    if (t >= 4 && textWelcomePressSpace.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      textWelcomePressSpace.tStart = t;  // (not accounting for frame time here)
      textWelcomePressSpace.frameNStart = frameN;  // exact frame index
      
      textWelcomePressSpace.setAutoDraw(true);
    }
    
    
    // if textWelcomePressSpace is active this frame...
    if (textWelcomePressSpace.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *keyWelcome* updates
    if (t >= 4 && keyWelcome.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      keyWelcome.tStart = t;  // (not accounting for frame time here)
      keyWelcome.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { keyWelcome.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { keyWelcome.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { keyWelcome.clearEvents(); });
    }
    
    // if keyWelcome is active this frame...
    if (keyWelcome.status === PsychoJS.Status.STARTED) {
      let theseKeys = keyWelcome.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _keyWelcome_allKeys = _keyWelcome_allKeys.concat(theseKeys);
      if (_keyWelcome_allKeys.length > 0) {
        keyWelcome.keys = _keyWelcome_allKeys[_keyWelcome_allKeys.length - 1].name;  // just the last key pressed
        keyWelcome.rt = _keyWelcome_allKeys[_keyWelcome_allKeys.length - 1].rt;
        keyWelcome.duration = _keyWelcome_allKeys[_keyWelcome_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    WelcomeScreenComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function WelcomeScreenRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'WelcomeScreen' ---
    WelcomeScreenComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('WelcomeScreen.stopped', globalClock.getTime());
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(keyWelcome.corr, level);
    }
    psychoJS.experiment.addData('keyWelcome.keys', keyWelcome.keys);
    if (typeof keyWelcome.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('keyWelcome.rt', keyWelcome.rt);
        psychoJS.experiment.addData('keyWelcome.duration', keyWelcome.duration);
        routineTimer.reset();
        }
    
    keyWelcome.stop();
    // the Routine "WelcomeScreen" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var blank500MaxDurationReached;
var blank500MaxDuration;
var blank500Components;
function blank500RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'blank500' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    blank500Clock.reset(routineTimer.getTime());
    routineTimer.add(0.500000);
    blank500MaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('blank500.started', globalClock.getTime());
    blank500MaxDuration = null
    // keep track of which components have finished
    blank500Components = [];
    blank500Components.push(textBlank500);
    
    blank500Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function blank500RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'blank500' ---
    // get current time
    t = blank500Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *textBlank500* updates
    if (t >= 0.0 && textBlank500.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      textBlank500.tStart = t;  // (not accounting for frame time here)
      textBlank500.frameNStart = frameN;  // exact frame index
      
      textBlank500.setAutoDraw(true);
    }
    
    
    // if textBlank500 is active this frame...
    if (textBlank500.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 0.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (textBlank500.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      textBlank500.tStop = t;  // not accounting for scr refresh
      textBlank500.frameNStop = frameN;  // exact frame index
      // update status
      textBlank500.status = PsychoJS.Status.FINISHED;
      textBlank500.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    blank500Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function blank500RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'blank500' ---
    blank500Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('blank500.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (blank500MaxDurationReached) {
        blank500Clock.add(blank500MaxDuration);
    } else {
        blank500Clock.add(0.500000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var SentenceLoop;
function SentenceLoopLoopBegin(SentenceLoopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    SentenceLoop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 5, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'test.xlsx',
      seed: undefined, name: 'SentenceLoop'
    });
    psychoJS.experiment.addLoop(SentenceLoop); // add the loop to the experiment
    currentLoop = SentenceLoop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    SentenceLoop.forEach(function() {
      snapshot = SentenceLoop.getSnapshot();
    
      SentenceLoopLoopScheduler.add(importConditions(snapshot));
      SentenceLoopLoopScheduler.add(trialRoutineBegin(snapshot));
      SentenceLoopLoopScheduler.add(trialRoutineEachFrame());
      SentenceLoopLoopScheduler.add(trialRoutineEnd(snapshot));
      SentenceLoopLoopScheduler.add(blank500RoutineBegin(snapshot));
      SentenceLoopLoopScheduler.add(blank500RoutineEachFrame());
      SentenceLoopLoopScheduler.add(blank500RoutineEnd(snapshot));
      SentenceLoopLoopScheduler.add(SentenceLoopLoopEndIteration(SentenceLoopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function SentenceLoopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(SentenceLoop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function SentenceLoopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var trialMaxDurationReached;
var trialMaxDuration;
var trialComponents;
function trialRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'trial' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    trialClock.reset(routineTimer.getTime());
    routineTimer.add(0.500000);
    trialMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('trial.started', globalClock.getTime());
    trialMaxDuration = null
    // keep track of which components have finished
    trialComponents = [];
    trialComponents.push(calibrationText);
    
    trialComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function trialRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'trial' ---
    // get current time
    t = trialClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *calibrationText* updates
    if (t >= 0 && calibrationText.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      calibrationText.tStart = t;  // (not accounting for frame time here)
      calibrationText.frameNStart = frameN;  // exact frame index
      
      calibrationText.setAutoDraw(true);
    }
    
    
    // if calibrationText is active this frame...
    if (calibrationText.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + 0.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (calibrationText.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      calibrationText.tStop = t;  // not accounting for scr refresh
      calibrationText.frameNStop = frameN;  // exact frame index
      // update status
      calibrationText.status = PsychoJS.Status.FINISHED;
      calibrationText.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    trialComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function trialRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'trial' ---
    trialComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('trial.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (trialMaxDurationReached) {
        trialClock.add(trialMaxDuration);
    } else {
        trialClock.add(0.500000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var GoodByeScreenMaxDurationReached;
var _keyGoodBye_allKeys;
var GoodByeScreenMaxDuration;
var GoodByeScreenComponents;
function GoodByeScreenRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'GoodByeScreen' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    GoodByeScreenClock.reset(routineTimer.getTime());
    routineTimer.add(20.000000);
    GoodByeScreenMaxDurationReached = false;
    // update component parameters for each repeat
    keyGoodBye.keys = undefined;
    keyGoodBye.rt = undefined;
    _keyGoodBye_allKeys = [];
    psychoJS.experiment.addData('GoodByeScreen.started', globalClock.getTime());
    GoodByeScreenMaxDuration = null
    // keep track of which components have finished
    GoodByeScreenComponents = [];
    GoodByeScreenComponents.push(textGoodBye);
    GoodByeScreenComponents.push(keyGoodBye);
    
    GoodByeScreenComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function GoodByeScreenRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'GoodByeScreen' ---
    // get current time
    t = GoodByeScreenClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *textGoodBye* updates
    if (t >= 0.0 && textGoodBye.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      textGoodBye.tStart = t;  // (not accounting for frame time here)
      textGoodBye.frameNStart = frameN;  // exact frame index
      
      textGoodBye.setAutoDraw(true);
    }
    
    
    // if textGoodBye is active this frame...
    if (textGoodBye.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (textGoodBye.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      textGoodBye.tStop = t;  // not accounting for scr refresh
      textGoodBye.frameNStop = frameN;  // exact frame index
      // update status
      textGoodBye.status = PsychoJS.Status.FINISHED;
      textGoodBye.setAutoDraw(false);
    }
    
    
    // *keyGoodBye* updates
    if (t >= 0.0 && keyGoodBye.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      keyGoodBye.tStart = t;  // (not accounting for frame time here)
      keyGoodBye.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { keyGoodBye.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { keyGoodBye.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { keyGoodBye.clearEvents(); });
    }
    frameRemains = 0.0 + 20 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (keyGoodBye.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      keyGoodBye.tStop = t;  // not accounting for scr refresh
      keyGoodBye.frameNStop = frameN;  // exact frame index
      // update status
      keyGoodBye.status = PsychoJS.Status.FINISHED;
      frameRemains = 0.0 + 20 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (keyGoodBye.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        keyGoodBye.tStop = t;  // not accounting for scr refresh
        keyGoodBye.frameNStop = frameN;  // exact frame index
        // update status
        keyGoodBye.status = PsychoJS.Status.FINISHED;
        keyGoodBye.status = PsychoJS.Status.FINISHED;
          }
        
      }
      
      // if keyGoodBye is active this frame...
      if (keyGoodBye.status === PsychoJS.Status.STARTED) {
        let theseKeys = keyGoodBye.getKeys({
          keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
          waitRelease: false
        });
        _keyGoodBye_allKeys = _keyGoodBye_allKeys.concat(theseKeys);
        if (_keyGoodBye_allKeys.length > 0) {
          keyGoodBye.keys = _keyGoodBye_allKeys[_keyGoodBye_allKeys.length - 1].name;  // just the last key pressed
          keyGoodBye.rt = _keyGoodBye_allKeys[_keyGoodBye_allKeys.length - 1].rt;
          keyGoodBye.duration = _keyGoodBye_allKeys[_keyGoodBye_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      GoodByeScreenComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function GoodByeScreenRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'GoodByeScreen' ---
      GoodByeScreenComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('GoodByeScreen.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(keyGoodBye.corr, level);
      }
      psychoJS.experiment.addData('keyGoodBye.keys', keyGoodBye.keys);
      if (typeof keyGoodBye.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('keyGoodBye.rt', keyGoodBye.rt);
          psychoJS.experiment.addData('keyGoodBye.duration', keyGoodBye.duration);
          routineTimer.reset();
          }
      
      keyGoodBye.stop();
      if (routineForceEnded) {
          routineTimer.reset();} else if (GoodByeScreenMaxDurationReached) {
          GoodByeScreenClock.add(GoodByeScreenMaxDuration);
      } else {
          GoodByeScreenClock.add(20.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
function importConditions(currentLoop) {
    return async function () {
      psychoJS.importAttributes(currentLoop.getCurrentTrial());
      return Scheduler.Event.NEXT;
      };
  }
  
  
async function quitPsychoJS(message, isCompleted) {
    // Check for and save orphaned data
    if (psychoJS.experiment.isEntryEmpty()) {
      psychoJS.experiment.nextEntry();
    }
    psychoJS.window.close();
    psychoJS.quit({message: message, isCompleted: isCompleted});
    
    return Scheduler.Event.QUIT;
  }
