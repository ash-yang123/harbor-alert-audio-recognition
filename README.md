
# Harbor-Alert-Audio-Recognition

## Overview 

Harbor Alert Audio Recognition is a project that uses audio processing to identify and classify different harbor alert signals for the RoboBoat competition. The goal is to identify various frequencies and specific patterns and determine which alert they represent.

## Setup and Usage

**Installation**

git clone https://github.com/ash-yang123/harbor-alert-audio-recognition.git

cd harbor-alert-audio-recognition

pip install -r requirements.txt

**Running the Programs**

python3 main.py

python3 processing_audio_files.py

python3 synthetic_audio_files.py

## How it Works

1. Identifies peaks (frequencies) of segments from the array using the Fast Fourier Transform (FFT) algorithm within a 5% accuracy.
2. Classifies each 0.1 second segment as silence or the target frequency.
3. Groups consecutive segments together with the same classification (blast or silence).  
4. Looks at the sequence and then determines whether or not a programmed pattern was detected.

## Recognized Signal Patterns

**One Blast Signal**: 1 second blast followed by 2 seconds of silence.
<img width="636" height="477" alt="Screenshot 2026-11-24 at 11 19 46 PM" src="https://github.com/user-attachments/assets/35743d43-6a7f-44c6-abae-44a5aa5d8128" />

**Two Blast Signal**: 0.5 second blast, 0.5 seconds of silence, 0.5 second blast, and then 2 seconds of silence.
<img width="637" height="478" alt="Screenshot 2026-11-24 at 11 20 38 PM" src="https://github.com/user-attachments/assets/a7162b4c-af19-47e3-b8c3-16f33ed80aad" />

## Files

- **main.py**: Starts an audio stream and runs chunks through the audio recognition pipeline (audio_processing.py).
- **processing_audio_files.py**: Reads a WAV recording and runs it through the audio recognition pipeline (audio_processing.py).
- **synthetic_audio.py**: Creates synthetic audio with adjustable frequency, gap or no gap, repeats, and time of blasts.
- **audio_processing.py**: Has peak finding, segmentation, and classification of blasts functions.

## Potential Improvements and Next Steps

- Improving the recognition of multiple consecutive alert signals
- Adjusting timing tolerances based on real-world testing
- Testing on water with wind and more background noise












