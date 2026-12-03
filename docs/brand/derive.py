"""Derive every product logo asset from the master mark docs/brand/source-a2.png.

The master is the AI-generated ink-drop sprite (candidate A2) on a uniform cream ground.
This script removes the ground by flood fill from the borders, then writes:

  frontend/src/assets/img/weknora.png   horizontal canvas 400x126, mark at left, transparent
  frontend/public/favicon.ico           16/32/48 from a padded square master
  cmd/desktop/build/appicon.png         1024 square, white rounded card + mark, transparent corners
  docs/images/logo.png                  945x650 transparent canvas, mark centered
  misc/intro-video/assets/logo-light.png / logo-dark.png  945x238 transparent, mark centered

Usage: python3 docs/brand/derive.py   (run from anywhere; paths are repo-relative)
"""
import sys
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parents[2]
SRC = REPO / "docs/brand/source-a2.png"
TOL = 30  # ground-removal tolerance per channel


def remove_ground(img):
    """Return img with the uniform background made transparent (flood fill from borders)."""
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    ground = px[5, 5][:3]

    def is_ground(p):
        return all(abs(p[i] - ground[i]) <= TOL for i in range(3))

    seen = [[False] * w for _ in range(h)]
    stack = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    while stack:
        x, y = stack.pop()
        if x < 0 or y < 0 or x >= w or y >= h or seen[y][x] or not is_ground(px[x, y]):
            continue
        seen[y][x] = True
        px[x, y] = (255, 255, 255, 0)
        stack.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    return img


def mark(size):
    """The transparent mark resized to `size` (square)."""
    return remove_ground(Image.open(SRC)).resize((size, size), Image.LANCZOS)


def paste_center(canvas, art):
    """Paste `art` centered on `canvas` (both RGBA)."""
    canvas.alpha_composite(art, ((canvas.width - art.width) // 2, (canvas.height - art.height) // 2))
    return canvas


def main():
    """Write every derived asset listed in the module docstring."""
    m1024 = mark(1024)

    sidebar = Image.new("RGBA", (400, 126), (0, 0, 0, 0))
    sidebar.alpha_composite(m1024.resize((118, 118), Image.LANCZOS), (0, 4))
    sidebar.save(REPO / "frontend/src/assets/img/weknora.png")

    fav = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    fav.alpha_composite(mark(448), (32, 32))
    fav.save(REPO / "frontend/public/favicon.ico",
             format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])

    card = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    card.paste((255, 255, 255, 255), (72, 72, 952, 952), _rounded(880, 200))
    card.alpha_composite(m1024.resize((660, 660), Image.LANCZOS), (182, 182))
    card.save(REPO / "cmd/desktop/build/appicon.png")

    readme = paste_center(Image.new("RGBA", (945, 650), (0, 0, 0, 0)), mark(560))
    readme.save(REPO / "docs/images/logo.png")

    for name in ("logo-light.png", "logo-dark.png"):
        strip = paste_center(Image.new("RGBA", (945, 238), (0, 0, 0, 0)), mark(200))
        strip.save(REPO / f"misc/intro-video/assets/{name}")
    print("derived assets written")


def _rounded(size, radius):
    """An L-mode mask of a rounded square, used as the paste mask for the app icon card."""
    mask = Image.new("L", (size, size), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    return mask


if __name__ == "__main__":
    sys.exit(main())
