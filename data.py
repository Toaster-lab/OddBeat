# To-do :
#  load data -> go to next mark -> if is a heartbeat? 
# -> Is there enough room to cut it out? -> cut out and save
# if anything is no -> skip it
import wfdb
import numpy as np 
from pathlib import Path

# loading data
def load_recording(patient_number):
    path = Path(__file__).parent / "data" / "mitdb" / str(patient_number)
    record = wfdb.rdrecord(path)
    labels = wfdb.rdann(path, "atr")
    column = record.sig_name.index("MLII")  # MLII is not always the first columns f. e. patient 114
    signal = record.p_signal[:, column]
    return signal, labels

# all the patient file numbers available : need this to iterate through:
all_patient_numbers = [100, 101, 103, 105, 106, 108, 109, 111, 112, 113, 114,
            115, 116, 117, 118, 119, 121, 122, 123, 124, 200, 201,
            202, 203, 205, 207, 208, 209, 210, 212, 213, 214, 215,
            219, 220, 221, 222, 223, 228, 230, 231, 232, 233, 234]

# get the relevant voltage readings of certain beat
def get_beat(signal, position):
    start = position - 90
    end = position + 160
    beat = signal[start : end]
    return beat


# to get labels:
# labels.sample[_], labels.symbol[_]
def find_valid_heartbeats(signal, labels):
    heartbeat_position = []
    heartbeat_label = []
    for i in range(len(labels.sample)):
        if labels.symbol[i] in ["V","N","R","L"]:  # filter out wanted beat-labels
            position = labels.sample[i]
            if position > 90 and position + 160 <= len(signal):  # check if heartbeat is complete
                heartbeat_position.append(position)
                heartbeat_label.append(labels.symbol[i])

    return heartbeat_position, heartbeat_label

# Trying to implement centering, so every beat is about the same height
def subtract_mean(beat):
    mean = np.mean(beat)
    beat = beat - mean
    return beat


def main():
    beats = []
    heartbeat_type = []
    patient_number = []
    for i in all_patient_numbers:   # iterating through patient files : have to be completed
        signal, labels = load_recording(i)
        heartbeat_position, heartbeat_label = find_valid_heartbeats(signal, labels)
        for j in range(len(heartbeat_position)):           # iterating through all beats and saving them
            beats.append(subtract_mean(get_beat(signal, heartbeat_position[j])))
            heartbeat_type.append(heartbeat_label[j])
            patient_number.append(i)            


    # test if everything saved correctly:    
    print(len(beats),len(heartbeat_type),len(patient_number)) # all should be equal 
    print(len(beats[0]))
    print(patient_number[0],patient_number[-1])            
    return beats, heartbeat_type, patient_number

# data  
beats, heartbeat_type, patient_number = main()
train_patients = [100, 108, 112, 113, 115, 117, 121, 122, 123, 209, 230, 234]
validation_patients = [208, 200, 106, 119, 228, 201, 116, 202, 101, 220, 105, 205]
test_patients = [233, 223, 203, 221, 213, 210, 215,
            103, 222, 114, 219, 212, 231,
            109, 111, 118, 124, 207, 214, 232]