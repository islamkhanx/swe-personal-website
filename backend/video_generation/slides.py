"""Compose the audience-facing frame for each saved storyboard scene."""
import re
from functools import lru_cache
from pathlib import Path

import font_roboto
from PIL import Image, ImageDraw, ImageFont

INK = "#f7f6f0"
BODY = "#d1d7d5"
AMBER = "#f4b765"
RULE = "#495754"
PANEL = "#1c2727"


@lru_cache(maxsize=48)
def font(size, bold=False):
    return ImageFont.truetype(font_roboto.RobotoBold if bold else font_roboto.Roboto, size)


def wrapped(text, face, width):
    """Wrap in pixels and split a word only when it exceeds the line width."""
    lines = []
    line = ""
    for word in text.split():
        candidate = (line + " " + word).strip()
        if face.getlength(candidate) <= width:
            line = candidate
            continue
        if line:
            lines.append(line)
        line = ""
        for char in word:
            if line and face.getlength(line + char) > width:
                lines.append(line)
                line = ""
            line += char
    if line:
        lines.append(line)
    return lines


def text_block(draw, text, xy, width, height, size, minimum, color=BODY, bold=False):
    x, y = xy
    for points in range(size, minimum - 1, -2):
        face = font(points, bold)
        leading = round(points * 1.23)
        lines = wrapped(text, face, width)
        if len(lines) * leading <= height:
            break
    visible = max(1, height // leading)
    if len(lines) > visible:
        lines = lines[:visible]
        tail = lines[-1].rstrip(" .,:;")
        while tail and face.getlength(tail + "…") > width:
            tail = tail[:-1]
        lines[-1] = tail + "…"
    for line in lines:
        draw.text((x, y), line, font=face, fill=color, anchor="lt")
        y += leading
    return y


def has_cue(text, cues):
    return any(cue in text for cue in cues)


def draw_symbol(draw, visual):
    """Use a pictogram when the saved direction names a recognizable subject."""
    draw.rounded_rectangle((901, 318, 1200, 588), radius=24, fill=PANEL)
    if has_cue(visual, ("search", "поиск", "іздеу", "magnif")):
        draw.ellipse((970, 377, 1086, 493), outline=AMBER, width=9)
        draw.line((1068, 477, 1137, 546), fill=AMBER, width=12)
    elif has_cue(visual, ("book", "catalog", "книг", "каталог", "кітап")):
        for side in (1, -1):
            draw.line([(1050, 415), (1050 + 38 * side, 395), (1050 + 95 * side, 391),
                       (1050 + 95 * side, 494), (1050 + 38 * side, 500), (1050, 521)],
                      fill=AMBER, width=6, joint="curve")
        draw.line((1050, 415, 1050, 521), fill=AMBER, width=6)
    elif has_cue(visual, ("code", "python", "program", "код", "программ", "бағдарлам")):
        draw.line([(995, 422), (964, 453), (995, 484)], fill=AMBER, width=8)
        draw.line([(1107, 422), (1138, 453), (1107, 484)], fill=AMBER, width=8)
        draw.line((1067, 402, 1033, 504), fill=INK, width=6)
    else:
        # Abstract storyboard frames, without suggesting quantities or data.
        for left, top, stroke in ((965, 380, RULE), (984, 400, BODY), (1003, 420, AMBER)):
            draw.rounded_rectangle((left, top, left + 138, top + 95), radius=8,
                                   fill=PANEL, outline=stroke, width=4)


def slide(scene: dict, index: int, total: int, path: Path):
    image = Image.new("RGB", (1280, 720), "#131919")
    draw = ImageDraw.Draw(image)
    draw.line((78, 86, 1202, 86), fill=RULE, width=2)
    draw.text((78, 42), f"{index + 1:02d} / {total:02d}",
              font=font(21, True), fill=AMBER, anchor="lt")
    title_end = text_block(draw, scene["title"], (76, 119), 1126, 149, 64, 40, INK, True)
    top = max(297, title_end + 38)
    visual = scene["visual"].casefold()
    narration = " ".join(scene["narration"].split())
    statements = [s for s in re.split(r"(?<=[.!?;。！？])\s+", narration) if s]
    if len(statements) >= 2 and has_cue(visual, ("compar", "versus", "side by side", "side-by-side",
                                                   "сравн", "сопостав", "салыстыр")):
        draw.line((640, top, 640, 580), fill=RULE, width=2)
        for left, statement in zip((78, 678), statements[:2]):
            draw.rectangle((left, top, left + 46, top + 5), fill=AMBER)
            text_block(draw, statement, (left, top + 34), 510, 240, 38, 30)
    elif len(statements) >= 2 and has_cue(visual, ("timeline", "steps", "sequence", "milestone",
                                                   "хронолог", "шаг", "этап", "кезең", "қадам", "уақыт шкал")):
        rows = statements[:3]
        gap = min(106, (585 - top) // len(rows))
        draw.line((93, top + 18, 93, top + 18 + gap * (len(rows) - 1)), fill=RULE, width=3)
        for i, statement in enumerate(rows):
            y = top + i * gap
            draw.ellipse((85, y + 10, 101, y + 26), fill=AMBER)
            text_block(draw, statement, (132, y), 1040, gap - 10, 35, 27)
    else:
        draw.rectangle((78, top, 136, top + 5), fill=AMBER)
        text_block(draw, " ".join(statements[:2]), (78, top + 37), 758, 242, 42, 32)
        draw_symbol(draw, visual)

    # Leave the bottom of the frame free for the player's caption overlay.
    image.save(path)
