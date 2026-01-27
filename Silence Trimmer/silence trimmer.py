import librosa
import soundfile as sf
import numpy as np

def main():
    audio, sample_rate = librosa.load("input.wav", sr=None)

    print("Audio loaded")
    print(f"Sample rate: {sample_rate}")
    print(f"Samples before trim: {len(audio)}")

if __name__ == "__main__":
    main()
