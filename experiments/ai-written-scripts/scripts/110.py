# packages: moviepy numpy
# task: create a video clip with effects
import numpy as np
from moviepy import (AudioClip, ColorClip, CompositeVideoClip, ImageClip, VideoClip,
                     VideoFileClip, concatenate_videoclips, vfx)


def frame(t):
    img = np.zeros((240, 320, 3), dtype=np.uint8)
    x = int(t / 2 * 280)
    img[100:140, x:x + 40] = (255, 180, 0)
    return img


moving = VideoClip(frame, duration=2)
background = ColorClip((320, 240), color=(20, 20, 80), duration=2)
square = np.full((40, 40, 3), 200, dtype=np.uint8)
logo = ImageClip(square).with_duration(2).with_position(("right", "top")).with_opacity(0.6)

scene = CompositeVideoClip([background, moving.with_opacity(0.8), logo])
scene = scene.with_effects([vfx.FadeIn(0.5), vfx.FadeOut(0.5)])

beep = AudioClip(lambda t: np.sin(2 * np.pi * 440 * t) * 0.3, duration=2, fps=44100)
scene = scene.with_audio(beep)

final = concatenate_videoclips([scene, scene.subclipped(0, 1).with_effects([vfx.MirrorX()])])
final.write_videofile("out.mp4", fps=24, codec="libx264", audio_codec="aac", logger=None)

with VideoFileClip("out.mp4") as clip:
    print(clip.size, clip.duration, clip.fps)
    clip.save_frame("frame.png", t=1.0)
    clip.resized(0.5).subclipped(0, 1).write_gif("out.gif", fps=10, logger=None)
print("done")
