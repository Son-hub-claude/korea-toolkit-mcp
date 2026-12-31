# packages: pydub
# task: edit and mix audio files
from pydub import AudioSegment
from pydub.generators import Sine, WhiteNoise
from pydub.silence import detect_nonsilent

tone_a = Sine(440).to_audio_segment(duration=1500).apply_gain(-6)
tone_b = Sine(660).to_audio_segment(duration=1500).apply_gain(-6)
noise = WhiteNoise().to_audio_segment(duration=3000).apply_gain(-30)
silence = AudioSegment.silent(duration=700)

song = tone_a.fade_in(200) + silence + tone_b.fade_out(300)
mixed = song.overlay(noise - 5)
louder = mixed + 3

first_second = louder[:1000]
reversed_clip = first_second.reverse()
looped = first_second * 3
joined = tone_a.append(tone_b, crossfade=250)

song.export("song.wav", format="wav")
looped.export("loop.wav", format="wav")

loaded = AudioSegment.from_wav("song.wav")
print("duration (s):", len(loaded) / 1000)
print("channels:", loaded.channels, "rate:", loaded.frame_rate)
print("dBFS:", round(loaded.dBFS, 2), "max:", loaded.max)
print("non-silent:", detect_nonsilent(loaded, min_silence_len=300, silence_thresh=-40))
mono_8k = loaded.set_frame_rate(8000).set_channels(1)
print(len(mono_8k.get_array_of_samples()), "samples")
print(len(joined), len(reversed_clip))
