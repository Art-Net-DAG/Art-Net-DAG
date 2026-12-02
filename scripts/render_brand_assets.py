"""Render sharp PNG banner and avatar for GitHub profile (2x retina)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

BG_TOP = (13, 17, 23)
BG_MID = (22, 27, 34)
BG_BOT = (33, 38, 45)
TEXT_PRIMARY = (240, 246, 252)
TEXT_MUTED = (139, 148, 158)
ACCENT_L = (88, 166, 255)
ACCENT_R = (163, 113, 247)


def _lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def _gradient_bg(w: int, h: int) -> Image.Image:
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        c = tuple(_lerp(BG_TOP[i], BG_BOT[i], t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return img


def _fonts() -> tuple[ImageFont.FreeTypeFont, ImageFont.FreeTypeFont, ImageFont.FreeTypeFont]:
    candidates = [
        Path("C:/Windows/Fonts/segoeuib.ttf"),
        Path("C:/Windows/Fonts/segoeui.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ]
    bold_path = next((p for p in candidates if p.exists()), None)
    regular_path = bold_path
    if bold_path and bold_path.name.endswith("b.ttf"):
        regular_path = bold_path.parent / "segoeui.ttf"
        if not regular_path.exists():
            regular_path = bold_path

    if bold_path is None:
        return (
            ImageFont.load_default(),
            ImageFont.load_default(),
            ImageFont.load_default(),
        )

    return (
        ImageFont.truetype(str(bold_path), 112),
        ImageFont.truetype(str(regular_path), 48),
        ImageFont.truetype(str(bold_path), 200),
    )


def _accent_line(draw: ImageDraw.ImageDraw, x1: int, y: int, width: int, thickness: int = 8) -> None:
    for i in range(width):
        t = i / max(width - 1, 1)
        color = tuple(_lerp(ACCENT_L[j], ACCENT_R[j], t) for j in range(3))
        draw.rectangle([x1 + i, y, x1 + i + 1, y + thickness], fill=color)


def render_banner() -> None:
    w, h = 1840, 430
    img = _gradient_bg(w, h)
    draw = ImageDraw.Draw(img)
    title_font, sub_font, _ = _fonts()

    draw.rounded_rectangle([0, 0, w - 1, h - 1], radius=24, outline=(48, 54, 61), width=2)
    _accent_line(draw, 88, 320, 560, 8)

    draw.text((88, 110), "ArtNet", font=title_font, fill=TEXT_PRIMARY)
    draw.text(
        (88, 240),
        "studio \u00b7 bots \u00b7 automation \u00b7 web",
        font=sub_font,
        fill=TEXT_MUTED,
    )

    cx, cy = 1620, 215
    draw.ellipse(
        [cx - 130, cy - 130, cx + 130, cy + 130],
        outline=ACCENT_L,
        width=4,
    )
    draw.ellipse(
        [cx - 88, cy - 88, cx + 88, cy + 88],
        outline=ACCENT_R,
        width=3,
    )

    ASSETS.mkdir(parents=True, exist_ok=True)
    img.save(ASSETS / "banner.png", format="PNG", optimize=True)
    print(f"Wrote {ASSETS / 'banner.png'}")


def render_avatar() -> None:
    size = 512
    img = _gradient_bg(size, size)
    draw = ImageDraw.Draw(img)
    _, _, letter_font = _fonts()

    draw.ellipse([8, 8, size - 8, size - 8], outline=ACCENT_L, width=6)
    w = size // 2
    _accent_line(draw, size // 2 - w // 2, size - 48, w, 6)

    text = "A"
    bbox = draw.textbbox((0, 0), text, font=letter_font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(
        ((size - tw) // 2 - bbox[0], (size - th) // 2 - 24 - bbox[1]),
        text,
        font=letter_font,
        fill=TEXT_PRIMARY,
    )

    sub = ImageFont.truetype(str(Path("C:/Windows/Fonts/segoeui.ttf")), 28) if Path(
        "C:/Windows/Fonts/segoeui.ttf"
    ).exists() else ImageFont.load_default()
    label = "ArtNet"
    bbox2 = draw.textbbox((0, 0), label, font=sub)
    tw2 = bbox2[2] - bbox2[0]
    draw.text(
        ((size - tw2) // 2, size - 88),
        label,
        font=sub,
        fill=TEXT_MUTED,
    )

    img.save(ASSETS / "avatar.png", format="PNG", optimize=True)
    print(f"Wrote {ASSETS / 'avatar.png'}")


if __name__ == "__main__":
    render_banner()
    render_avatar()