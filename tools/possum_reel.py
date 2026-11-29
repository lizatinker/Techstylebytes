"""Sneaky Possum reel on the Tech Style Bytes template. Run from a folder containing fonts/*.ttf."""
import os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_reel as R
from anita_reel import photo_scene, end_card as score_card

I = "/home/claude/techstylebytes/images/sneaky-possum-"
SIGN, GUAC, WINDOW, FOOD = I + "lunch-sign-abercrombie-street.jpg", I + "guacamole-wine-bar.jpg", I + "window-abercrombie-street.jpg", I + "bowl-popcorn-chips.jpg"


def main(out):
    scenes = [
        photo_scene(dict(photo=SIGN, dur=3.2, f0=(.4, .6), f1=(.4, .55), z0=1.0, z1=1.12, y=330,
                         lines=[("kicker", "ABERCROMBIE ST, CHIPPENDALE", None), ("big", "My local", None), ("big", "dive bar", "dive bar")])),
        photo_scene(dict(photo=GUAC, dur=3.0, f0=(.5, .6), f1=(.5, .55), z0=1.0, z1=1.1, y=330,
                         lines=[("kicker", "WALK IN, SIT AT THE BAR", None), ("big", "Happy hour", None), ("big", "until 6", "until 6")])),
        photo_scene(dict(photo=FOOD, dur=3.0, f0=(.5, .5), f1=(.5, .45), z0=1.0, z1=1.1, y=1040,
                         lines=[("kicker", "THE FOOD", None), ("big", "Get the burger", None), ("big", "or the poke bowl", "or the poke bowl")])),
        photo_scene(dict(photo=WINDOW, dur=3.0, f0=(.5, .45), f1=(.5, .42), z0=1.0, z1=1.1, y=1040,
                         lines=[("kicker", "HONEST REVIEW", None), ("big", "Bit grungy.", None), ("big", "Still my fave.", "Still my fave.")])),
        [score_card("7/10")] * int(3.0 * R.FPS),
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
    main(sys.argv[1] if len(sys.argv) > 1 else "sneaky-possum-reel.mp4")
