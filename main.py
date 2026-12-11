import queue
import numpy as np
import sounddevice as sd
from collections import deque as dq
from math import ceil

from config import sampling_rate, target_freq, chunk_size, channels
from audio_processing import interpret_blasts, type_of_blast, chop 

overlap = .5 # 50% overlap between the audio chunks
buffer_seconds = 4 # analyze four seconds of audio at a time in order to identify the whole alert pattern

max_chunks = ceil((sampling_rate * buffer_seconds ) / chunk_size) # calculates how many chunks in four seconds (around 43 chunks needed for four seconds and it will round up to 44)
new_chunks = max(1, int(max_chunks * (1 - overlap))) # makes sure at least one chunk is collected before analyzing

rolling_signal = dq(maxlen = max_chunks) # makes sure the older elements are removed when the max length is surpassed
audio_queue = queue.Queue(maxsize = max_chunks * 2) 

def audio_callback(indata, frames, time, status):
    chunk = indata[:, 0].copy()
        
# put_nowait makes sure that the callback is returned quickly
    try:
        audio_queue.put_nowait(chunk) 
    except queue.Full: # handles if the queue is full
        try:
            audio_queue.get_nowait()
        except queue.Empty:
            pass
        try:
            audio_queue.put_nowait(chunk) # prioritizes the new audio
        except queue.Full:
            pass
        
def process_audio(signal):
    chopped_signal = chop(signal, target_freq, sampling_rate)
    blast_type = type_of_blast(chopped_signal)
    return interpret_blasts(blast_type)

def start_stream():
    last_result = None
    chunks_since_check = 0 # for overlap
    try:
        # opens the microphone
        with sd.InputStream(
            samplerate=sampling_rate,
            blocksize=chunk_size,
            channels=channels,
            dtype='float32',
            callback=audio_callback
        ):
            while True:
                chunk = audio_queue.get()
                rolling_signal.append(chunk)
                chunks_since_check += 1
                
                if len(rolling_signal) == max_chunks and chunks_since_check >= new_chunks:
                    signal = np.concatenate(rolling_signal)
                    
                    result = process_audio(signal)
                    
                    if result in ['1 blast signal', '2 blast signal']:
                        if result != last_result: # stops it from repeatedly printing the result
                            print(result)
                            last_result = result
                    
                    chunks_since_check = 0
                
    except KeyboardInterrupt:
        print('stream ended')
        

start_stream()
