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
        if labels.symbol[i] in ["V","N","R","L"]:
            position = labels.sample[i]
            if position > 90 and position + 160 <= len(signal):
                heartbeat_position.append(position)
                heartbeat_label.append(labels.symbol[i])

    return heartbeat_position, heartbeat_label

def main():
    beats = []
    heartbeat_type = []
    patient_number = []
    for i in range(100, 110):
        signal, labels = load_recording(i)
        heartbeat_position, heartbeat_label = find_valid_heartbeats(signal, labels)
        for j in range(len(heartbeat_position)):
            beats.append(get_beat(signal, heartbeat_position[j]))
            heartbeat_type.append(heartbeat_label[j])
            patient_number.append(i)            


    # test if everything saved correctly:    
    print(len(beats),len(heartbeat_type),len(patient_number)) # all should be equal 
    print(len(beats[0]))
    print(patient_number[0],patient_number[-1])            
    return beats, heartbeat_type, patient_number

if __name__ == "__main__":
    main()