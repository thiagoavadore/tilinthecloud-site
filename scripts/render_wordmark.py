#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools", "uharfbuzz"]
# ///
"""Typeset the "thiago de faria" lockup: three-body mark + Nexa Bold wordmark as outlines (ADR 0023).

Run from the repo root: `uv run scripts/render_wordmark.py`. Writes the three SVG lockups and two
PNGs into assets/brand/. Needs Nexa Bold installed (not redistributed here) and `rsvg-convert`.
Geometry is the tilinthecloud lockup's (ADR 0013): 120 tall, 72pt type, -0.375 tracking, baseline 78.
"""

import argparse
import subprocess
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "assets" / "brand"
DEFAULT_FONT = Path.home() / "Library" / "Fonts" / "Nexa Bold.otf"

WORDS = ["thiago", "de", "faria"]
HEIGHT = 120
TYPE_SIZE = 72
TRACKING = -0.375      # per glyph, the old lockup's letter-spacing
WORD_GAP = 0.11        # em; the "little space" around "de" (a full Nexa space is 0.2 em)
TEXT_X = 131.99        # where the wordmark starts, right of the mark
BASELINE_Y = 78
RIGHT_PAD = 7.5

COPPER = "#CC7A3B"
# Per file: orbit rings, orbiting bodies and the neutral ink of the wordmark. Copper is the accent in all.
VARIANTS = {
    "thiagodefaria-logo.svg": {"ring": "#C9CDD2", "body": "#414042", "ink": "#414042"},           # light backgrounds
    "thiagodefaria-logo-reversed.svg": {"ring": "#FFFFFF", "body": "#FFFFFF", "ink": "#FFFFFF"},  # dark backgrounds
    "thiagodefaria-logo-site.svg": {"ring": "#4E596B", "body": "#ECE7DB", "ink": "#ECE7DB"},      # site header
}
PNG_FOR = ["thiagodefaria-logo.svg", "thiagodefaria-logo-reversed.svg"]

# The three-body mark, same geometry as tilinthecloud-mark.svg, placed as in the old lockup.
MARK = """  <g transform="translate(7.5 7.5) scale(.875)">
    <g fill="none" stroke="{ring}" stroke-width="3">
      <ellipse cx="60" cy="60" rx="46" ry="17"/>
      <ellipse cx="60" cy="60" rx="46" ry="17" transform="rotate(60 60 60)"/>
      <ellipse cx="60" cy="60" rx="46" ry="17" transform="rotate(120 60 60)"/>
    </g>
    <circle cx="106" cy="60" r="8.5" fill="{body}"/>
    <circle cx="37" cy="99.8" r="8.5" fill="{body}"/>
    <circle cx="37" cy="20.2" r="8.5" fill="{body}"/>
    <circle cx="60" cy="60" r="11" fill="{copper}"/>
  </g>"""


def short(value):
    return f"{value:.2f}".rstrip("0").rstrip(".")


def outline_words(font_path):
    """Return ({word: path data}, end x). Each word is shaped on its own, then placed left to right."""
    glyphs = TTFont(font_path).getGlyphSet()
    face = hb.Face(hb.Blob.from_file_path(str(font_path)))
    shaper = hb.Font(face)
    scale = TYPE_SIZE / face.upem

    paths = {}
    x = TEXT_X
    for word in WORDS:
        buf = hb.Buffer()
        buf.add_str(word)
        buf.guess_segment_properties()
        hb.shape(shaper, buf)
        pen = SVGPathPen(glyphs, ntos=short)
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            name = shaper.glyph_to_string(info.codepoint)
            # Font units are y-up; SVG is y-down, so flip y around the baseline.
            place = (scale, 0, 0, -scale, x + pos.x_offset * scale, BASELINE_Y - pos.y_offset * scale)
            glyphs[name].draw(TransformPen(pen, place))
            x += pos.x_advance * scale + TRACKING
        paths[word] = pen.getCommands()
        x += WORD_GAP * TYPE_SIZE
    return paths, x - WORD_GAP * TYPE_SIZE


def lockup_svg(paths, width, colours, accent):
    fill = {word: colours["ink"] for word in WORDS}
    for word in (["de"] if accent == "de" else ["thiago", "faria"]):
        fill[word] = COPPER
    words = "\n".join(f'  <path fill="{fill[word]}" d="{paths[word]}"/>' for word in WORDS)
    mark = MARK.format(ring=colours["ring"], body=colours["body"], copper=COPPER)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {short(width)} {HEIGHT}" role="img" aria-label="thiago de faria">\n'
        f"{mark}\n{words}\n</svg>\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--font", type=Path, default=DEFAULT_FONT, help="path to Nexa Bold (.otf)")
    parser.add_argument("--accent", choices=["names", "de"], default="de", help="which part of the name is copper")
    parser.add_argument("--out", type=Path, default=BRAND, help="output directory")
    args = parser.parse_args()

    paths, text_end = outline_words(args.font)
    width = text_end + RIGHT_PAD
    args.out.mkdir(parents=True, exist_ok=True)
    for filename, colours in VARIANTS.items():
        (args.out / filename).write_text(lockup_svg(paths, width, colours, args.accent))
        print(f"wrote {filename} ({short(width)} x {HEIGHT})")
    for filename in PNG_FOR:
        png = (args.out / filename).with_suffix(".png")
        subprocess.run(["rsvg-convert", "-h", str(HEIGHT * 2), str(args.out / filename), "-o", str(png)], check=True)
        print(f"wrote {png.name}")


if __name__ == "__main__":
    main()
