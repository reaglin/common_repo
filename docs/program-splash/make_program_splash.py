"""Draws the splash screens of the programs that are not PlusBooks, from programs.json (Ron, 2026-12-27).

    python -I -X utf8 docs/program-splash/make_program_splash.py            # every program, into samples/
    python -I -X utf8 docs/program-splash/make_program_splash.py gamify     # only that one

Top: the program (icon, name, purpose, "Starting..."), on its own color. Bottom: the softwareplus.ai band, the same everywhere,
with six products chosen for the program's audience. Needs Pillow and Windows' Segoe UI fonts.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REPOS = HERE.parent.parent
ICONS = REPOS / "SoftwarePlus" / "site" / "images" / "icons"
FONTS = Path(r"C:\Windows\Fonts")
W, H, TOP = 960, 540, 290
INK, MUTED, AMBER, WHITE = "#16202E", "#4A5566", "#F2A900", "#FFFFFF"


def font(size, bold=False):
    return ImageFont.truetype(str(FONTS / ("segoeuib.ttf" if bold else "segoeui.ttf")), size)


def fit(draw, text, size, width, bold=False):
    """The largest font up to size in which text is no wider than width."""
    while draw.textlength(text, font=font(size, bold)) > width:
        size -= 1
    return font(size, bold)


def tile(path, size):
    """An icon with rounded corners, so square and rounded source icons look alike."""
    icon = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS)
    big = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(big).rounded_rectangle((0, 0, size * 4 - 1, size * 4 - 1), radius=int(size * 4 * 0.2), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(icon, (0, 0), big.resize((size, size), Image.LANCZOS))
    return out


def splash(program, names):
    img = Image.new("RGB", (W, H), program["color"])
    d = ImageDraw.Draw(img)
    x = 56
    icon = REPOS / program["icon"] if "icon" in program else ICONS / f"{program['id']}.png"
    if icon.exists():
        plate = 168
        d.rounded_rectangle((x - 6, 61 - 6, x + plate + 5, 61 + plate + 5), radius=40, fill=WHITE)
        mark = tile(icon, plate)
        img.paste(mark, (x, 61), mark)
        x += plate + 44
    else:
        print(f"  {program['id']}: no icon ({icon.name}), drawn without one")
    d.text((x, 116), program["name"], font=fit(d, program["name"], 68, W - x - 40, True), fill=WHITE, anchor="lm")
    d.text((x, 180), program["purpose"], font=fit(d, program["purpose"], 28, W - x - 40), fill=WHITE, anchor="lm")
    d.text((x, 226), "Starting\N{HORIZONTAL ELLIPSIS}", font=font(20), fill=WHITE, anchor="lm")

    d.rectangle((0, TOP, W, H), fill=WHITE)
    d.rectangle((0, TOP, W, TOP + 5), fill=AMBER)
    d.text((40, TOP + 48), "softwareplus.ai", font=font(46, True), fill=INK, anchor="lm")
    d.text((W - 40, TOP + 51), "More programs and software textbooks", font=font(24), fill=MUTED, anchor="rm")
    size, column = 88, (W - 40) / 6
    for i, other in enumerate(program["others"]):
        centre = 20 + column * (i + 0.5)
        mark = tile(ICONS / f"{other}.png", size)
        img.paste(mark, (round(centre - size / 2), TOP + 92), mark)
        d.text((centre, TOP + 206), names[other], font=fit(d, names[other], 17, column - 8), fill=INK, anchor="mm")
    d.rectangle((0, 0, W - 1, H - 1), outline=INK)
    return img


def main():
    data = json.loads((HERE / "programs.json").read_text(encoding="utf-8"))
    wanted = set(sys.argv[1:])
    unknown = wanted - {p["id"] for p in data["programs"]}
    if unknown:
        sys.exit(f"not in programs.json: {', '.join(sorted(unknown))}")
    (HERE / "samples").mkdir(exist_ok=True)
    for program in data["programs"]:
        if wanted and program["id"] not in wanted:
            continue
        assert len(set(program["others"])) == 6 and program["id"] not in program["others"], program["id"]
        out = HERE / "samples" / f"{program['id']}.png"
        splash(program, data["names"]).save(out, optimize=True)
        print(out.name, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
