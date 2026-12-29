# To-do :
#  load data -> go to next mark -> if is a heartbeat? 
# -> Is there enough room to cut it out? -> cut out and save
# if anything is no -> skip it

# loading data
import wfdb

def load_recording(patient_number):
    record = wfdb.rdrecord(f"data/mitdb/{patient_number}")
    labels = wfdb.rdann(f"data/mitdb/{patient_number}", "atr")
    signal = record.p_signal[:, 0]
    return signal, labels

def get_beat(signal, position):
    position = labels.sample[position]
    start = position - 90
    end = position + 160
    beat = signal[start : end]
    return beat


# to get labels:
# labels.sample[_], labels.symbol(_)
