import queue
import numpy as np
import sounddevice as sd
from collections import deque as dq
from audio_processing import interpret_blasts, type_of_blast, chop 

sampling_rate = 44100 #data points per second
target_freq = 1000 #target frequency
chunk_size = 4096

#later for when I add overlapping collection
#analysis_window = chunk_size * 2
#overlap = .5
channels = 1
buffer_seconds = 4 

max_chunks = int((sampling_rate / chunk_size ) * buffer_seconds) # calculates how many chunks in four seconds
rolling_signal = dq(maxlen=max_chunks)

audio_queue = queue.Queue()

def audio_callback(indata, frames, time, status):
    audio_queue.put(indata.copy())
    
def start_stream():
    last_result = None
    try:
        with sd.InputStream(
            samplerate=sampling_rate,
            blocksize=chunk_size,
            channels=channels,
            dtype='float32',
            callback=audio_callback
        ):
            while True:
                chunk = audio_queue.get()
                rolling_signal.append(chunk[:, 0])
                if len(rolling_signal) == max_chunks:
                    signal = np.concatenate(rolling_signal)
                           
                    result = interpret_blasts(type_of_blast(chop(signal, target_freq, sampling_rate)))
                    if result != last_result: # makes it so it doesn't continuously return the type of blast
                        print(result)
                        last_result = result
                
    except KeyboardInterrupt:
        print('stream ended')
        
start_stream()
    


    

