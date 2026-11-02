import numpy as np
from helpers import math_helpers
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import pandas as pd
import glob
import re
import os
import json

class Trial:
    def __init__(self, trialData):

        #Get trial number
        self.trialNumber = trialData['trialNumber']
    
        # Get positions of player, cabin, lighthouse, start, and sun
        self.playerPos = np.array([trialData['endPosition.x'], trialData['endPosition.z']])
        self.realCabinPos = np.array([trialData['realCabinPosition.x'], trialData['realCabinPosition.z']])
        self.realLighthousePos = np.array([trialData['realLighthousePosition.x'], trialData['realLighthousePosition.z']])
        self.realStartPos = np.array([trialData['startPosition.x'], trialData['startPosition.z']])
        self.sunPos = np.array([trialData['sunPosition.x'], trialData['sunPosition.z']])
        
        # Get user selected positions
        self.userStartPos = np.array([trialData['userSelectedStartPosition.x'], trialData['userSelectedStartPosition.z']])
        self.userLighthousePos = np.array([trialData['userSelectedLightHousePosition.x'], trialData['userSelectedLightHousePosition.z']])
        self.userCabinPos = np.array([trialData['userSelectedCabinPosition.x'], trialData['userSelectedCabinPosition.z']])
        
        # Get true angles of start, lighthouse, cabin, and sun
        self.startAngleTrue = math_helpers.relAngle(self.playerPos,self.realStartPos)
        self.lhAngleTrue = math_helpers.relAngle(self.playerPos,self.realLighthousePos)
        self.cabinAngleTrue = math_helpers.relAngle(self.playerPos,self.realCabinPos)
        self.sunAngle = math_helpers.relAngle(self.playerPos,self.sunPos)

        # Get pointed angles of start, lighthouse, and cabin
        self.startAnglePointed = math_helpers.relAngle(self.playerPos, self.userStartPos)
        self.lhAnglePointed = math_helpers.relAngle(self.playerPos,self.userLighthousePos)
        self.cabinAnglePointed = math_helpers.relAngle(self.playerPos,self.userCabinPos)

        # Distance from player to start, lighthouse, and cabin
        self.playerStartDist = np.linalg.norm(self.playerPos - self.realStartPos)
        self.playerLhDist = np.linalg.norm(self.playerPos - self.realLighthousePos)
        self.playerCabinDist = np.linalg.norm(self.playerPos - self.realCabinPos)
    
def printTrial(trial):
    print('StartAngle, True = %.2f'%trial.startAngleTrue)
    print('StartAngle, Pointed = %.2f'%trial.startAnglePointed)
    print('LighthouseAngle, True = %.2f'%trial.lhAngleTrue)
    print('LighthouseAngle, Pointed = %.2f'%trial.lhAnglePointed)
    print('CabinAngle, True = %.2f'%trial.cabinAngleTrue)
    print('CabinAngle, Pointed = %.2f'%trial.cabinAnglePointed)

def plotTrial(trial):
    plt.figure(figsize=(10, 10))
    plt.plot(trial.playerPos[0], trial.playerPos[1], '+', color='green', markersize=10) 
    plt.plot(trial.realStartPos[0], trial.realStartPos[1], 'ok')

    plt.plot(trial.realLighthousePos[0], trial.realLighthousePos[1], 'or')
    plt.plot(trial.realCabinPos[0], trial.realCabinPos[1], 'ob')

    lighthousePointedPos = trial.playerPos + trial.playerLhDist*np.array([math.cos(trial.lhAnglePointed), math.sin(trial.lhAnglePointed)])
    cabinPointedPos = trial.playerPos + trial.playerCabinDist*np.array([math.cos(trial.cabinAnglePointed), math.sin(trial.cabinAnglePointed)])

    plt.plot(lighthousePointedPos[0], lighthousePointedPos[1], 'x', color='orange')
    plt.plot(cabinPointedPos[0], cabinPointedPos[1], 'x', color='cyan')

    arrowLen = 500
    headWidth = 100
    arrowWidth = 10
    plt.arrow(trial.playerPos[0], trial.playerPos[1], arrowLen*math.cos(trial.startAngleTrue), arrowLen*math.sin(trial.startAngleTrue), color='black', width=arrowWidth, head_width=headWidth)
    plt.arrow(trial.playerPos[0], trial.playerPos[1], arrowLen*math.cos(trial.startAnglePointed), arrowLen*math.sin(trial.startAnglePointed), color='black', width=arrowWidth, head_width=headWidth, linestyle='--')

    plt.arrow(trial.playerPos[0], trial.playerPos[1], arrowLen*math.cos(trial.lhAngleTrue), arrowLen*math.sin(trial.lhAngleTrue), color='red', width=arrowWidth, head_width=headWidth)
    plt.arrow(trial.playerPos[0], trial.playerPos[1], arrowLen*math.cos(trial.lhAnglePointed), arrowLen*math.sin(trial.lhAnglePointed), color='orange', width=arrowWidth, head_width=headWidth, linestyle='--')

    plt.arrow(trial.playerPos[0], trial.playerPos[1], arrowLen*math.cos(trial.cabinAngleTrue), arrowLen*math.sin(trial.cabinAngleTrue), color='blue', width=arrowWidth, head_width=headWidth)
    plt.arrow(trial.playerPos[0], trial.playerPos[1], arrowLen*math.cos(trial.cabinAnglePointed), arrowLen*math.sin(trial.cabinAnglePointed), color='cyan', width=arrowWidth, head_width=headWidth, linestyle='--')

    textOffset = 100
    plt.text(trial.playerPos[0] + textOffset, trial.playerPos[1] + textOffset, 'Player', color='green')
    plt.text(trial.realStartPos[0] + textOffset, trial.realStartPos[1] + textOffset, 'Start', color='black')
    plt.text(trial.realLighthousePos[0] + textOffset, trial.realLighthousePos[1] + textOffset, 'Lighthouse', color='red')
    plt.text(trial.realCabinPos[0] + textOffset, trial.realCabinPos[1] + textOffset, 'Cabin', color='blue')
    plt.text(lighthousePointedPos[0] + textOffset, lighthousePointedPos[1] + textOffset, 'Lighthouse Pointed', color='orange')
    plt.text(cabinPointedPos[0] + textOffset, cabinPointedPos[1] + textOffset, 'Cabin Pointed', color='cyan')

    parPoly = patches.Polygon([trial.parA, trial.parB, trial.parD, trial.parC], color='purple', alpha=0.5)
    plt.gca().add_patch(parPoly)

    plt.title('Path %d'%trial.trialNumber)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()

def df_from_trials(trials):
    trial_df = pd.DataFrame()
    trial_df = trial_df.assign(trial_number = [trial.trialNumber for trial in trials])
    trial_df = trial_df.assign(complexity_len = [trial.complexity_len for trial in trials])
    trial_df = trial_df.assign(complexity_ang = [trial.complexity_ang for trial in trials])
    trial_df = trial_df.assign(Sun_Angle = [trial.sunAngle for trial in trials])
    trial_df = trial_df.assign(TrueStart_Angle = [trial.startAngleTrue for trial in trials])
    trial_df = trial_df.assign(TrueLH_Angle = [trial.lhAngleTrue for trial in trials])
    trial_df = trial_df.assign(TrueCabin_Angle = [trial.cabinAngleTrue for trial in trials])
    trial_df = trial_df.assign(PointedStart_Angle = [trial.startAnglePointed for trial in trials])
    trial_df = trial_df.assign(PointedLH_Angle = [trial.lhAnglePointed for trial in trials])
    trial_df = trial_df.assign(PointedCabin_Angle = [trial.cabinAnglePointed for trial in trials])

    return trial_df

def position_df_from_trials(trials):
    position_df = pd.DataFrame()
    position_df = position_df.assign(trial_number = [trial.trialNumber for trial in trials])
    position_df = position_df.assign(complexity_len = [trial.complexity_len for trial in trials])
    position_df = position_df.assign(complexity_ang = [trial.complexity_ang for trial in trials])
    position_df = position_df.assign(Player_Position = [trial.playerPos for trial in trials])
    position_df = position_df.assign(Sun_Position = [trial.sunPos for trial in trials])
    position_df = position_df.assign(TrueStart_Position = [trial.realStartPos for trial in trials])
    position_df = position_df.assign(TrueLH_Position = [trial.realLighthousePos for trial in trials])
    position_df = position_df.assign(TrueCabin_Position = [trial.realCabinPos for trial in trials])
    position_df = position_df.assign(PointedStart_Position = [trial.userStartPos for trial in trials])
    position_df = position_df.assign(PointedLH_Position = [trial.userLighthousePos for trial in trials])
    position_df = position_df.assign(PointedCabin_Position = [trial.userCabinPos for trial in trials])

    return position_df

def complexity_from_dir(dir):
    files = glob.glob(os.path.join(dir,'*','*.csv'))
    # file names are of the form pathNum_length_angle.csv
    regex = re.compile('(\d+)_(\d+)_(\d+).csv')
    file_info = [regex.findall(f)[0] for f in files]
    complexity_len = np.array([int(f[1]) for f in file_info])
    complexity_ang = np.array([int(f[2]) for f in file_info])
    return complexity_len, complexity_ang


# Parse files to get data
def trials_from_file(file_path, complexity_len, complexity_ang):
    # Load the JSON data
    data = pd.read_json(file_path)
    events = pd.json_normalize(data['eventDataList'])  # Flatten the eventDataList into a DataFrame
    trials = []
    num_trials = len(events)
    for k in range(num_trials):
        trialData = events.iloc[k]
        # Skip tutorial trial 0
        if trialData['trialNumber'] == 0:
            continue
        trial = Trial(trialData)
        trial.complexity_len = complexity_len[k - 1] 
        trial.complexity_ang = complexity_ang[k - 1]
        trials.append(trial)
    return trials