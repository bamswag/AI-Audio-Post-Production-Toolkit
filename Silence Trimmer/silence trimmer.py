import librosa
import soundfile as sf

def main():
    audio, sample_rate = librosa.load("input.wav", sr=None)

    trimmed_audio, _ = librosa.effects.trim(audio)

    print(f"Samples before trim: {len(audio)}")
    print(f"Samples after trim: {len(trimmed_audio)}")

if __name__ == "__main__":
    main()
