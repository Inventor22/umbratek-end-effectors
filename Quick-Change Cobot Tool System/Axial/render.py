# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0", "pyvista>=0.47", "numpy", "pillow>=10"]
# ///
"""Animate the lift-and-pull cycle directly from the CAD. Run with uv run render.py."""
import argparse
import sys

import numpy as np
import pyvista as pv
from PIL import Image, ImageDraw

import axial as a

sys.path.insert(0, str(a.HERE.parent.parent / "Pen Holder"))
from render_pen_holder import font, to_polydata  # noqa: E402

PAPER = "#f4f7f9"
INK = "#152c40"
TEAL = "#006e6e"


class View:
    def __init__(self, size, center, direction, height, up=(0, 0, 1)):
        self.plot = pl = pv.Plotter(off_screen=True, window_size=size, lighting="none")
        pl.set_background(PAPER)
        for point, strength in [((150, -180, 350), .83), ((-100, 270, 160), .54),
                                ((-300, -100, 80), .36), ((130, 80, -120), .22)]:
            pl.add_light(pv.Light(position=point, focal_point=center, intensity=strength,
                                  light_type="scene light"))
        pl.camera_position = [tuple(np.add(center, np.multiply(direction, 350))), center, up]
        pl.enable_parallel_projection()
        pl.camera.parallel_scale = height/2
        self.actors = {}
        self.forks = []

    def add(self, name, obj):
        mesh, _ = to_polydata(obj)
        actor = self.plot.add_mesh(mesh, color=a.color(name), ambient=.26, diffuse=.76,
                                   specular=.19, specular_power=32, reset_camera=False)
        self.actors.setdefault(name, []).append(actor)
        if name == "Fork":
            self.forks.append(actor)

    def image(self):
        self.plot.reset_camera_clipping_range()
        self.plot.render()
        return Image.fromarray(self.plot.screenshot(return_img=True)).convert("RGB")

    def pose(self, slide, lift_frame, rise):
        for i, actor in enumerate(self.forks):
            actor.visibility = i == lift_frame
            actor.position = (0, slide, 0)
        for name in ("PCB", "Pads", a.TOOLS[3]):
            for actor in self.actors[name]:
                actor.position = (0, 0, rise)
        for actor in self.actors["Contacts"]:
            actor.position = (0, 0, min(rise, a.FREE-a.PAD_Z))


def title(img, tag, heading):
    d = ImageDraw.Draw(img)
    d.text((46, 32), tag, font=font(23, True), fill=TEAL)
    d.text((44, 65), heading, font=font(44, True), fill=INK)


def motion(items):
    removable = "Stop" not in items
    out = (a.HERE / "Removable" if removable else a.HERE) / "Renders"
    out.mkdir(exist_ok=True, parents=True)
    center = (0, 22, 30) if removable else (0, 9, 31)
    view = View((1440, 1350), center, (-.62, 1, .62), 129 if removable else 121)
    for name, part in a.posed(items):
        view.add(name, part)
    for k in range(1, 7):
        view.add("Fork", a.gate(k*a.LIFT/6, removable=removable))
    steps = [("Lift the rounded end", "Catch the oval opening and lift the tip about 2 mm."),
             ("Pull outward", "Keep the end raised as the half-pill clears its recess."),
             ("Let the tab relax", "The stop screw keeps the fork captive."),
             ("Remove the tool", "Pull straight away from J6 without twisting.")]
    # Positions are (fork travel, lift frame, tool travel) at each key frame.
    poses = [(0, 0, 0), (0, 6, 0)]
    if removable:
        steps[1:3] = [("Clear the recess", "Keep the lip raised for the first 14 mm."),
                      ("Release the lip", "Keep hold of the fork as the lip relaxes."),
                      ("Pull the fork free", "At about 29 mm the tool is free. The fork can slide out completely.")]
        poses += [(a.RELAX, 6, 0), (a.RELAX, 0, 0), (a.DETACHED, 0, 0), (a.DETACHED, 0, 30)]
        lengths = (7, 10, 7, 24, 16)
    else:
        poses += [(a.TRAVEL, 6, 0), (a.TRAVEL, 0, 0), (a.TRAVEL, 0, 30)]
        lengths = (7, 16, 7, 16)
    frames, durations = [], []
    for stage, length in enumerate(lengths):
        for j in range(length):
            t = j/max(length-1, 1)
            t = t*t*(3-2*t)
            slide, k, rise = ((1-t)*p+t*q for p, q in zip(poses[stage], poses[stage+1]))
            view.pose(slide, round(k), rise)
            img = Image.new("RGB", (1440, 1560), PAPER)
            img.paste(view.image(), (0, 120))
            title(img, "UTRA  6-1000     /     LIFT AND PULL", steps[stage][0])
            d = ImageDraw.Draw(img)
            d.text((46, 1454), steps[stage][1], font=font(35), fill=INK)
            stride = 1352 // len(steps)
            for i in range(len(steps)):
                d.rectangle((46+stride*i, 1522, 32+stride*(i+1), 1530),
                            fill=TEAL if i<=stage else "#ccdae3")
            frames.append(img.resize((720, 780), Image.Resampling.LANCZOS))
            durations.append(1650 if stage==len(steps)-1 and j==length-1 else 650 if j==0 else 75)
        print(steps[stage][0], flush=True)
    view.plot.close()
    palette = Image.fromarray(np.vstack([np.asarray(im)[::6, ::6] for im in frames])).quantize(256)
    frames = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
    frames[0].save(out / "Change.gif", append_images=frames[1:], duration=durations,
                   save_all=True, loop=0, optimize=False)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--removable", action="store_true", help="show a complete fork withdrawal")
    motion(a.parts(removable=cli.parse_args().removable))
