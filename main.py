import librosa
import numpy as np

# Track 1
audio1, sr1 = librosa.load("silence trimmer/input.wav", sr=None)
rms1 = np.mean(librosa.feature.rms(y=audio1))
centroid1 = np.mean(librosa.feature.spectral_centroid(y=audio1, sr=sr1))

# Track 2
audio2, sr2 = librosa.load("track2.wav", sr=None)
rms2 = np.mean(librosa.feature.rms(y=audio2))
centroid2 = np.mean(librosa.feature.spectral_centroid(y=audio2, sr=sr2))

print("Track 1 RMS:", rms1)
print("Track 1 Brightness:", centroid1)

print("Track 2 RMS:", rms2)
print("Track 2 Brightness:", centroid2)
