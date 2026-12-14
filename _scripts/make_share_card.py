"""Build the 1200x630 link-preview image (assets/images/ted-share-card.jpg).

Social sites (LinkedIn, Slack, X, iMessage...) show this image when someone
shares https://tedprodromou.github.io/. index.md points to it in its
`image:` front matter.

To change the wording, edit the TEXT section below, then rebuild:

    python3 -m venv .venv && .venv/bin/pip install pillow   # first time only
    .venv/bin/python _scripts/make_share_card.py

Run it from the repo root. It overwrites assets/images/ted-share-card.jpg.
Then commit and push. If you change the wording, update the `alt:` text
under `image:` in index.md to match.

This folder starts with an underscore, so Jekyll doesn't publish it.
Fonts come from macOS (/System/Library/Fonts/Supplemental).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
PHOTO = REPO / "assets/images/ted-balloon-flight.jpg"
OUT = REPO / "assets/images/ted-share-card.jpg"

# ---- TEXT: edit these lines to change the wording ----
NAME = "Ted Prodromou"
HEADLINE = "Technical documentation leader"
SUBHEAD = "20+ years at Google and Meta"
CTA = "See writing samples →"
URL = "tedprodromou.github.io"
# --------------------------------------------------------

W, H = 1200, 630
PURPLE = (114, 83, 237)  # Just the Docs link purple
INK = (39, 38, 46)
GREY = (95, 99, 112)
BG = (255, 255, 255)

FONTS = "/System/Library/Fonts/Supplemental/"


def bold(size):
    return ImageFont.truetype(FONTS + "Arial Bold.ttf", size)


def regular(size):
    return ImageFont.truetype(FONTS + "Arial.ttf", size)


def main():
    img = Image.new("RGB", (W, H), BG)

    # Photo: scale the portrait photo to full height and place it on the left
    photo = Image.open(PHOTO).convert("RGB")
    photo_w = round(photo.width * H / photo.height)
    photo = photo.resize((photo_w, H), Image.LANCZOS)
    img.paste(photo, (0, 0))

    d = ImageDraw.Draw(img)
    # Purple divider between photo and text
    d.rectangle([photo_w, 0, photo_w + 10, H], fill=PURPLE)

    x = photo_w + 60
    d.text((x, 150), NAME, font=bold(68), fill=INK)
    d.text((x, 245), HEADLINE, font=regular(38), fill=INK)
    d.text((x, 295), SUBHEAD, font=regular(38), fill=GREY)
    d.text((x, 395), CTA, font=bold(36), fill=PURPLE)
    d.text((x, 470), URL, font=regular(30), fill=GREY)

    # Warn if any line runs off the right edge
    for text, font in [(NAME, bold(68)), (HEADLINE, regular(38)),
                       (SUBHEAD, regular(38)), (CTA, bold(36)), (URL, regular(30))]:
        if x + d.textlength(text, font=font) > W - 40:
            print(f"Warning: line is too long and may be cut off: {text!r}")

    img.save(OUT, "JPEG", quality=88, optimize=True)
    print(f"Wrote {OUT.relative_to(REPO)} ({W}x{H})")


if __name__ == "__main__":
    main()
