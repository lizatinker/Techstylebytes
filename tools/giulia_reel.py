"""Cafe Giulia reel on the Tech Style Bytes template. Run from a folder containing fonts/*.ttf."""
import os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_reel as R
from anita_reel import photo_scene, end_card as score_card

I = "/home/claude/techstylebytes/images/cafe-giulia-"
CORNER, PLATE, INSIDE, STOOLS = I + "corner-abercrombie-meagher.jpg", I + "poached-eggs-toast-coffee.jpg", I + "red-banquette-interior.jpg", I + "coffee-counter-red-stools.jpg"


def main(out):
    scenes = [
        photo_scene(dict(photo=CORNER, dur=3.2, f0=(.45, .45), f1=(.45, .42), z0=1.0, z1=1.12, y=330,
                         lines=[("kicker", "CHIPPENDALE, SYDNEY", None), ("big", "The locals'", None), ("big", "breakfast spot", "breakfast spot")])),
        photo_scene(dict(photo=PLATE, dur=3.2, f0=(.45, .6), f1=(.45, .55), z0=1.0, z1=1.12, y=330,
                         lines=[("kicker", "EGGS, TOAST + COFFEE", None), ("big", "Around $15", "Around $15"), ("body", "Tomato included. No add-ons.", None)])),
        photo_scene(dict(photo=INSIDE, dur=3.0, f0=(.6, .5), f1=(.6, .45), z0=1.0, z1=1.1, y=1040,
                         lines=[("kicker", "CAFE GIULIA", None), ("big", "Every meal", None), ("big", "perfect", "perfect")])),
        photo_scene(dict(photo=STOOLS, dur=2.8, f0=(.45, .55), f1=(.45, .5), z0=1.0, z1=1.1, y=330,
                         lines=[("kicker", "MY SPOT", None), ("big", "The window seat", "The window seat")])),
        [score_card("10/10")] * int(3.0 * R.FPS),
    ]
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}",
                           "-r", str(R.FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    xf = int(R.XF * R.FPS); tail = None
    for i, frames in enumerate(scenes):
        if tail:
            for j in range(xf):
                frames[j] = Image.blend(tail[j], frames[j], (j + 1) / (xf + 1))
        last = i == len(scenes) - 1
        for fr in (frames if last else frames[:-xf]):
            ff.stdin.write(fr.tobytes())
        tail = None if last else frames[-xf:]
    ff.stdin.close(); ff.wait()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "cafe-giulia-reel.mp4")
