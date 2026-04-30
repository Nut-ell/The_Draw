from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "src" / "assets"
STORE_ASSETS = ROOT / "store_assets"

TITLE_BG = ASSETS / "ui" / "bg_title.png"
RESULT_BG = ASSETS / "ui" / "bg_result.png"
DRAW_BUTTON = ASSETS / "ui" / "btn_draw.webp"
CARD_BACK = ASSETS / "cards" / "card_back.png"
CARD_EMPRESS = ASSETS / "cards" / "card_03_empress.png"
CARD_STAR = ASSETS / "cards" / "card_17_star.png"
CARD_SUN = ASSETS / "cards" / "card_19_sun.png"
LOCALES_EN = ROOT / "src" / "locales" / "en.json"

FONT_SERIF = Path("C:/Windows/Fonts/georgia.ttf")
FONT_SERIF_BOLD = Path("C:/Windows/Fonts/georgiab.ttf")
FONT_SANS = Path("C:/Windows/Fonts/arial.ttf")
FONT_SANS_BOLD = Path("C:/Windows/Fonts/arialbd.ttf")

SCREEN_GROUPS = {
    "phone": (1080, 1920),
    "tablet_7in": (1080, 1920),
    "tablet_10in": (1440, 2560),
}


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size=size)


def fit_image(path: Path, size: tuple[int, int]) -> Image.Image:
    image = Image.open(path).convert("RGBA")
    return ImageOps.fit(image, size, method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))


def resize_to_width(image: Image.Image, width: int) -> Image.Image:
    scale = width / image.width
    size = (width, max(1, round(image.height * scale)))
    return image.resize(size, Image.Resampling.LANCZOS)


def resize_to_height(image: Image.Image, height: int) -> Image.Image:
    scale = height / image.height
    size = (max(1, round(image.width * scale)), height)
    return image.resize(size, Image.Resampling.LANCZOS)


def text_width(draw: ImageDraw.ImageDraw, text: str, text_font: ImageFont.FreeTypeFont) -> int:
    bbox = draw.textbbox((0, 0), text, font=text_font)
    return bbox[2] - bbox[0]


def wrap_text(draw: ImageDraw.ImageDraw, text: str, text_font: ImageFont.FreeTypeFont, max_width: int) -> str:
    lines: list[str] = []
    for paragraph in text.splitlines():
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            candidate = f"{current} {word}"
            if text_width(draw, candidate, text_font) <= max_width:
                current = candidate
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return "\n".join(lines)


def fit_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font_path: Path,
    max_width: int,
    max_height: int,
    start_size: int,
    min_size: int,
    spacing_ratio: float = 0.24,
) -> tuple[ImageFont.FreeTypeFont, str, int]:
    for size in range(start_size, min_size - 1, -2):
        text_font = font(font_path, size)
        wrapped = wrap_text(draw, text, text_font, max_width)
        spacing = max(4, int(size * spacing_ratio))
        bbox = draw.multiline_textbbox((0, 0), wrapped, font=text_font, spacing=spacing, align="center")
        if bbox[2] - bbox[0] <= max_width and bbox[3] - bbox[1] <= max_height:
            return text_font, wrapped, spacing
    fallback = font(font_path, min_size)
    wrapped = wrap_text(draw, text, fallback, max_width)
    spacing = max(4, int(min_size * spacing_ratio))
    return fallback, wrapped, spacing


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    center: tuple[int, int],
    text: str,
    text_font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    spacing: int,
    shadow_offset: tuple[int, int] | None = None,
    shadow_fill: tuple[int, int, int, int] = (0, 0, 0, 80),
) -> None:
    if shadow_offset:
        draw.multiline_text(
            (center[0] + shadow_offset[0], center[1] + shadow_offset[1]),
            text,
            font=text_font,
            fill=shadow_fill,
            anchor="mm",
            align="center",
            spacing=spacing,
        )
    draw.multiline_text(
        center,
        text,
        font=text_font,
        fill=fill,
        anchor="mm",
        align="center",
        spacing=spacing,
    )


def add_panel(
    base: Image.Image,
    box: tuple[int, int, int, int],
    radius: int,
    fill: tuple[int, int, int, int],
    outline: tuple[int, int, int, int],
    outline_width: int,
) -> None:
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=outline_width)
    base.alpha_composite(overlay)


def add_shadowed_asset(
    base: Image.Image,
    asset: Image.Image,
    center: tuple[int, int],
    target_height: int,
    rotation: float = 0.0,
    shadow_blur: int = 24,
    shadow_alpha: int = 88,
) -> None:
    sprite = resize_to_height(asset, target_height)
    if rotation:
        sprite = sprite.rotate(rotation, expand=True, resample=Image.Resampling.BICUBIC)

    shadow = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    shadow_alpha_img = sprite.getchannel("A").point(lambda value: min(shadow_alpha, value))
    shadow.putalpha(shadow_alpha_img)
    shadow = shadow.filter(ImageFilter.GaussianBlur(shadow_blur))

    x = int(center[0] - sprite.width / 2)
    y = int(center[1] - sprite.height / 2)
    base.alpha_composite(shadow, (x + shadow_blur // 2, y + shadow_blur))
    base.alpha_composite(sprite, (x, y))


def add_top_and_bottom_tone(base: Image.Image) -> None:
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    width, height = base.size
    draw.rectangle((0, 0, width, int(height * 0.18)), fill=(255, 248, 236, 36))
    draw.rectangle((0, int(height * 0.75), width, height), fill=(91, 61, 34, 28))
    overlay = overlay.filter(ImageFilter.GaussianBlur(28))
    base.alpha_composite(overlay)


def scene_title(size: tuple[int, int]) -> Image.Image:
    canvas = fit_image(TITLE_BG, size)
    add_top_and_bottom_tone(canvas)
    draw = ImageDraw.Draw(canvas)
    width, height = size

    small_font = font(FONT_SANS_BOLD, round(width * 0.028))
    title_font = font(FONT_SERIF_BOLD, round(width * 0.078))
    sub_font, sub_text, sub_spacing = fit_text(
        draw,
        "A quiet tarot ritual for the day ahead.",
        FONT_SERIF,
        max_width=round(width * 0.72),
        max_height=round(height * 0.1),
        start_size=round(width * 0.04),
        min_size=round(width * 0.026),
    )
    footer_font, footer_text, footer_spacing = fit_text(
        draw,
        "No ads. No sign-up. Open and go.",
        FONT_SANS,
        max_width=round(width * 0.74),
        max_height=round(height * 0.08),
        start_size=round(width * 0.032),
        min_size=round(width * 0.022),
    )

    draw_centered_text(
        draw,
        (width // 2, round(height * 0.11)),
        "DAILY TAROT",
        small_font,
        fill=(121, 89, 51, 255),
        spacing=4,
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.27)),
        "THE DRAW",
        title_font,
        fill=(77, 49, 23, 255),
        spacing=8,
        shadow_offset=(0, 2),
        shadow_fill=(255, 245, 224, 130),
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.345)),
        sub_text,
        sub_font,
        fill=(96, 68, 34, 230),
        spacing=sub_spacing,
    )

    button = Image.open(DRAW_BUTTON).convert("RGBA")
    button = resize_to_width(button, round(width * 0.72))
    base_y = round(height * 0.56)
    canvas.alpha_composite(button, (round((width - button.width) / 2), round(base_y - button.height / 2)))

    hint_font = font(FONT_SANS_BOLD, round(width * 0.03))
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.595)),
        "Draw today's card",
        hint_font,
        fill=(90, 61, 30, 235),
        spacing=4,
    )

    panel_box = (
        round(width * 0.12),
        round(height * 0.77),
        round(width * 0.88),
        round(height * 0.87),
    )
    add_panel(
        canvas,
        panel_box,
        radius=round(width * 0.035),
        fill=(255, 250, 241, 176),
        outline=(164, 123, 72, 180),
        outline_width=max(2, round(width * 0.0032)),
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.82)),
        footer_text,
        footer_font,
        fill=(98, 69, 35, 255),
        spacing=footer_spacing,
    )
    return canvas


def scene_reveal(size: tuple[int, int]) -> Image.Image:
    canvas = fit_image(RESULT_BG, size)
    add_top_and_bottom_tone(canvas)
    draw = ImageDraw.Draw(canvas)
    width, height = size

    badge_font = font(FONT_SANS_BOLD, round(width * 0.028))
    headline_font, headline_text, headline_spacing = fit_text(
        draw,
        "One draw. Once a day.",
        FONT_SERIF_BOLD,
        max_width=round(width * 0.78),
        max_height=round(height * 0.1),
        start_size=round(width * 0.065),
        min_size=round(width * 0.04),
    )
    copy_font, copy_text, copy_spacing = fit_text(
        draw,
        "All 22 Major Arcana with a slow, elegant reveal.",
        FONT_SERIF,
        max_width=round(width * 0.8),
        max_height=round(height * 0.11),
        start_size=round(width * 0.038),
        min_size=round(width * 0.024),
    )
    chip_font, chip_text, chip_spacing = fit_text(
        draw,
        "22 Major Arcana   Daily draw   English + Japanese",
        FONT_SANS_BOLD,
        max_width=round(width * 0.82),
        max_height=round(height * 0.08),
        start_size=round(width * 0.03),
        min_size=round(width * 0.021),
        spacing_ratio=0.16,
    )

    draw_centered_text(
        draw,
        (width // 2, round(height * 0.1)),
        "THE RITUAL",
        badge_font,
        fill=(120, 89, 51, 255),
        spacing=4,
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.17)),
        headline_text,
        headline_font,
        fill=(77, 49, 23, 255),
        spacing=headline_spacing,
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.245)),
        copy_text,
        copy_font,
        fill=(95, 68, 34, 230),
        spacing=copy_spacing,
    )

    card_back = Image.open(CARD_BACK).convert("RGBA")
    card_front = Image.open(CARD_STAR).convert("RGBA")
    add_shadowed_asset(canvas, card_back, (round(width * 0.34), round(height * 0.54)), round(height * 0.35), rotation=-11)
    add_shadowed_asset(canvas, card_back, (round(width * 0.68), round(height * 0.52)), round(height * 0.35), rotation=10)
    add_shadowed_asset(canvas, card_front, (width // 2, round(height * 0.52)), round(height * 0.39), rotation=0)

    panel_box = (
        round(width * 0.09),
        round(height * 0.79),
        round(width * 0.91),
        round(height * 0.885),
    )
    add_panel(
        canvas,
        panel_box,
        radius=round(width * 0.035),
        fill=(255, 249, 239, 178),
        outline=(162, 122, 73, 180),
        outline_width=max(2, round(width * 0.0032)),
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.838)),
        chip_text,
        chip_font,
        fill=(95, 68, 34, 255),
        spacing=chip_spacing,
    )
    return canvas


def scene_message(size: tuple[int, int], message: str) -> Image.Image:
    canvas = fit_image(RESULT_BG, size)
    add_top_and_bottom_tone(canvas)
    draw = ImageDraw.Draw(canvas)
    width, height = size

    badge_font = font(FONT_SANS_BOLD, round(width * 0.028))
    headline_font, headline_text, headline_spacing = fit_text(
        draw,
        "Carry a gentle message into your day",
        FONT_SERIF_BOLD,
        max_width=round(width * 0.8),
        max_height=round(height * 0.11),
        start_size=round(width * 0.056),
        min_size=round(width * 0.034),
    )
    name_font = font(FONT_SERIF_BOLD, round(width * 0.056))
    message_font, message_text, message_spacing = fit_text(
        draw,
        message,
        FONT_SERIF,
        max_width=round(width * 0.68),
        max_height=round(height * 0.14),
        start_size=round(width * 0.04),
        min_size=round(width * 0.026),
    )

    draw_centered_text(
        draw,
        (width // 2, round(height * 0.1)),
        "TODAY'S CARD",
        badge_font,
        fill=(120, 89, 51, 255),
        spacing=4,
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.17)),
        headline_text,
        headline_font,
        fill=(77, 49, 23, 255),
        spacing=headline_spacing,
    )

    card = Image.open(CARD_EMPRESS).convert("RGBA")
    accent_card = Image.open(CARD_SUN).convert("RGBA")
    add_shadowed_asset(canvas, accent_card, (round(width * 0.24), round(height * 0.42)), round(height * 0.23), rotation=-9)
    add_shadowed_asset(canvas, card, (width // 2, round(height * 0.47)), round(height * 0.39), rotation=0)

    panel_box = (
        round(width * 0.13),
        round(height * 0.69),
        round(width * 0.87),
        round(height * 0.9),
    )
    add_panel(
        canvas,
        panel_box,
        radius=round(width * 0.04),
        fill=(255, 250, 242, 192),
        outline=(161, 121, 72, 188),
        outline_width=max(2, round(width * 0.0034)),
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.75)),
        "The Empress",
        name_font,
        fill=(79, 50, 23, 255),
        spacing=6,
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.825)),
        message_text,
        message_font,
        fill=(95, 68, 34, 245),
        spacing=message_spacing,
    )
    return canvas


def scene_illustrations(size: tuple[int, int]) -> Image.Image:
    canvas = fit_image(TITLE_BG, size)
    add_top_and_bottom_tone(canvas)
    draw = ImageDraw.Draw(canvas)
    width, height = size

    badge_font = font(FONT_SANS_BOLD, round(width * 0.028))
    headline_font, headline_text, headline_spacing = fit_text(
        draw,
        "Original spirit-animal illustrations",
        FONT_SERIF_BOLD,
        max_width=round(width * 0.82),
        max_height=round(height * 0.11),
        start_size=round(width * 0.054),
        min_size=round(width * 0.034),
    )
    copy_font, copy_text, copy_spacing = fit_text(
        draw,
        "Art Nouveau-inspired Major Arcana for a calm daily ritual.",
        FONT_SERIF,
        max_width=round(width * 0.8),
        max_height=round(height * 0.1),
        start_size=round(width * 0.036),
        min_size=round(width * 0.024),
    )
    footer_font, footer_text, footer_spacing = fit_text(
        draw,
        "Beautiful cards. Gentle guidance. One quiet moment each day.",
        FONT_SANS_BOLD,
        max_width=round(width * 0.8),
        max_height=round(height * 0.08),
        start_size=round(width * 0.03),
        min_size=round(width * 0.022),
        spacing_ratio=0.16,
    )

    draw_centered_text(
        draw,
        (width // 2, round(height * 0.095)),
        "ARTWORK",
        badge_font,
        fill=(120, 89, 51, 255),
        spacing=4,
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.16)),
        headline_text,
        headline_font,
        fill=(77, 49, 23, 255),
        spacing=headline_spacing,
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.23)),
        copy_text,
        copy_font,
        fill=(95, 68, 34, 230),
        spacing=copy_spacing,
    )

    card_left = Image.open(CARD_SUN).convert("RGBA")
    card_center = Image.open(CARD_EMPRESS).convert("RGBA")
    card_right = Image.open(CARD_STAR).convert("RGBA")
    add_shadowed_asset(canvas, card_left, (round(width * 0.28), round(height * 0.52)), round(height * 0.29), rotation=-12)
    add_shadowed_asset(canvas, card_right, (round(width * 0.72), round(height * 0.52)), round(height * 0.29), rotation=12)
    add_shadowed_asset(canvas, card_center, (width // 2, round(height * 0.49)), round(height * 0.34), rotation=0)

    panel_box = (
        round(width * 0.1),
        round(height * 0.79),
        round(width * 0.9),
        round(height * 0.885),
    )
    add_panel(
        canvas,
        panel_box,
        radius=round(width * 0.035),
        fill=(255, 249, 239, 182),
        outline=(162, 122, 73, 182),
        outline_width=max(2, round(width * 0.0032)),
    )
    draw_centered_text(
        draw,
        (width // 2, round(height * 0.838)),
        footer_text,
        footer_font,
        fill=(95, 68, 34, 255),
        spacing=footer_spacing,
    )
    return canvas


def export_jpeg(image: Image.Image, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(target, format="JPEG", quality=92, subsampling=0, optimize=True)


def main() -> None:
    locale = load_json(LOCALES_EN)
    empress_message = locale["cards"]["the_empress"]["message"]

    for group_name, size in SCREEN_GROUPS.items():
        output_dir = STORE_ASSETS / group_name
        export_jpeg(scene_title(size), output_dir / f"{group_name}_01_title.jpg")
        export_jpeg(scene_reveal(size), output_dir / f"{group_name}_02_reveal.jpg")
        export_jpeg(scene_message(size, empress_message), output_dir / f"{group_name}_03_message.jpg")
        export_jpeg(scene_illustrations(size), output_dir / f"{group_name}_04_illustrations.jpg")
        print(f"Generated {group_name} screenshots in {output_dir}")


if __name__ == "__main__":
    main()
