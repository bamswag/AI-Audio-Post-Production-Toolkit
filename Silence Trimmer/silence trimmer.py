import librosa
import soundfile as sf
import numpy as np

def main():
    audio, sample_rate = librosa.load("input.wav", sr=None)

    trimmed_audio, _ = librosa.effects.trim(audio)

    sf.write("output_trimmed.wav", trimmed_audio, sample_rate)

    print("Silence trimming complete")


if __name__ == "__main__":
    main()
