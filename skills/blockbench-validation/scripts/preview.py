# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Render a fixed orthographic GIF from a supported numeric clip."""
import argparse
import base64
import io
from pathlib import Path

import numpy as np
from PIL import Image
from sample import Clip, check, rotation


# Upper left, upper right, lower left in model space.
FACES = dict(north=[6, 2, 4], south=[3, 7, 1], west=[2, 3, 0],
             east=[7, 6, 5], up=[3, 7, 2], down=[0, 4, 1])


def textures(model):
    result = []
    for t in model["textures"]:
        source = t.get("source", "")
        check(source.startswith("data:image/png;base64,"), "Expected embedded PNG")
        image = Image.open(io.BytesIO(base64.b64decode(source.split(",", 1)[1]))).convert("RGBA")
        w, h = [t.get("uv_" + k) or model["resolution"][k] for k in ("width", "height")]
        check(w > 0 and h > 0 and image.width*h == image.height*w, "Unsupported atlas aspect")
        result.append((np.asarray(image), w, h, t.get("render_mode") == "emissive"))
    return result


def surface(buf, depth, points, face, atlas):
    tex, width, height, glow = atlas
    p, right, bottom = points
    u, v = right-p, bottom-p
    normal = np.cross(u, v)
    det = normal[2]
    # Screen coordinates flip both X and Y. Winding differs on caps.
    if abs(det) < 1e-8:
        return
    bounds = np.vstack((points, p+u+v))[:, :2]
    x, y = np.maximum(0, np.floor(bounds.min(0)).astype(int))
    end_x, end_y = np.minimum(buf.shape[:2][::-1], np.ceil(bounds.max(0)).astype(int))
    if end_x <= x or end_y <= y:
        return
    yy, xx = np.ogrid[y:end_y, x:end_x]
    xx, yy = xx+.5-p[0], yy+.5-p[1]
    a = (xx*v[1] - yy*v[0])/det
    b = (yy*u[0] - xx*u[1])/det
    z = p[2] + a*u[2] + b*v[2]
    region = depth[y:end_y, x:end_x]
    rows, cols = np.where((a >= 0) & (a < 1) & (b >= 0) & (b < 1) & (z < region))
    if not len(rows):
        return
    a, b = a[rows, cols], b[rows, cols]
    angle = face.get("rotation", 0)
    check(angle in (0, 90, 180, 270), "Unsupported UV rotation")
    for _ in range(angle // 90):
        a, b = b, 1-a
    x1, y1, x2, y2 = face["uv"]
    check(0 <= min(x1, x2) <= max(x1, x2) <= width and
          0 <= min(y1, y2) <= max(y1, y2) <= height, "UV outside atlas")
    iu = ((x1+(x2-x1)*a)*tex.shape[1]/width).astype(int).clip(0, tex.shape[1]-1)
    iv = ((y1+(y2-y1)*b)*tex.shape[0]/height).astype(int).clip(0, tex.shape[0]-1)
    pixels = tex[iv, iu]
    visible = pixels[:, 3] >= 128
    rows, cols = rows[visible], cols[visible]
    region[rows, cols] = z[rows, cols]
    normal *= -np.sign(det)/np.linalg.norm(normal)
    brightness = 1 if glow else .72 + .28*max(0, normal @ np.array([-.25, -.73, -.62]))
    buf[y+rows, x+cols] = pixels[visible, :3]*brightness


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("clip")
    parser.add_argument("output", type=Path)
    parser.add_argument("--rate", type=int, default=20)
    parser.add_argument("--slow", type=int, default=1)
    parser.add_argument("--yaw", type=float, default=18)
    parser.add_argument("--pitch", type=float, default=-8)
    parser.add_argument("--ticks", nargs=2, type=int)
    args = parser.parse_args()
    clip = Clip(args.project, args.clip, args.rate)
    start, stop = args.ticks or (0, clip.last)
    check(0 <= start < stop <= clip.last and args.slow >= 1, "Invalid interval or speed")
    check(not args.output.exists(), "Use a fresh output path")
    atlas = textures(clip.model)
    view = rotation([args.pitch, args.yaw, 0])
    view[:2] *= -1
    frames = []
    sizes = np.array([640, 480])
    lo, hi = np.full(2, np.inf), np.full(2, -np.inf)
    for tick in range(start, stop):
        frame = {uid: points @ view.T for uid, points in clip.frame(tick).items()}
        xy = np.vstack(list(frame.values()))[:, :2]
        lo, hi = np.minimum(lo, xy.min(0)), np.maximum(hi, xy.max(0))
        frames.append(frame)
    scale = .9 * min(sizes / np.maximum(hi-lo, 1e-5))
    center = sizes/2 - scale*(lo+hi)/2
    images = []
    for frame in frames:
        buf = np.full((480, 640, 3), [28, 32, 39], dtype=np.uint8)
        depth = np.full(buf.shape[:2], np.inf)
        for uid, points in frame.items():
            pts = points*scale
            pts[:, :2] += center
            for name, face in clip.items[uid]["faces"].items():
                idx = face.get("texture")
                if idx is None or not face.get("enabled", True):
                    continue
                check(type(idx) is int and 0 <= idx < len(atlas), "Invalid texture index")
                surface(buf, depth, pts[FACES[name]], face, atlas[idx])
        images.append(Image.fromarray(buf).quantize(colors=256))
    duration = max(10, round(100*args.slow/args.rate)*10)
    with args.output.open("xb") as file:
        images[0].save(file, format="GIF", save_all=True, append_images=images[1:],
                       duration=duration, loop=0, optimize=False)


if __name__ == "__main__":
    main()
