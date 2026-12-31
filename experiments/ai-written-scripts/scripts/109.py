# packages: librosa numpy soundfile
# task: analyze audio features
import librosa
import numpy as np
import soundfile as sf

sr = 22050
t = np.linspace(0, 4, sr * 4, endpoint=False)
tone = 0.4 * np.sin(2 * np.pi * 220 * t) + 0.2 * np.sin(2 * np.pi * 440 * t)
clicks = librosa.clicks(times=np.arange(0, 4, 0.5), sr=sr, length=len(t))
sf.write("test.wav", tone + clicks * 0.5, sr)

y, sr = librosa.load("test.wav", sr=None)
print("duration:", librosa.get_duration(y=y, sr=sr))

tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
print("tempo:", np.atleast_1d(tempo)[0], "beats:", librosa.frames_to_time(beats, sr=sr).round(2))

mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
chroma = librosa.feature.chroma_stft(y=y, sr=sr)
centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
mel = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=64)
mel_db = librosa.power_to_db(mel, ref=np.max)

print("mfcc:", mfcc.shape, "chroma:", chroma.shape, "mel:", mel_db.shape)
print("centroid mean:", centroid.mean())

harmonic, percussive = librosa.effects.hpss(y)
shifted = librosa.effects.pitch_shift(y, sr=sr, n_steps=2)
resampled = librosa.resample(y, orig_sr=sr, target_sr=16000)
sf.write("shifted.wav", shifted, sr)
print(harmonic.std(), percussive.std(), len(resampled))
