from PIL import Image, ImageChops, ImageDraw

from backend.video_generation.slides import font, slide, wrapped


def test_visual_direction_selects_layout_without_becoming_slide_copy(tmp_path, monkeypatch):
    drawn = []
    draw_text = ImageDraw.ImageDraw.text

    def record(draw, xy, text, *args, **kwargs):
        drawn.append(text)
        return draw_text(draw, xy, text, *args, **kwargs)

    monkeypatch.setattr(ImageDraw.ImageDraw, "text", record)
    scene = {
        "title": "Кітапты брондау",
        "narration": "Кітапты таңдаңыз. Бос данасын брондаңыз. Хабарлама келген соң алыңыз.",
        "visual": "Show the three steps as a timeline.",
    }
    slide(scene, 0, 3, tmp_path / "timeline.png")
    assert scene["title"] in drawn and "Бос данасын брондаңыз." in drawn
    assert "timeline" not in " ".join(drawn)
    scene["visual"] = "Compare the two methods side by side."
    slide(scene, 0, 3, tmp_path / "comparison.png")
    with Image.open(tmp_path / "timeline.png") as timeline, Image.open(tmp_path / "comparison.png") as comparison:
        assert timeline.size == comparison.size == (1280, 720)
        assert ImageChops.difference(timeline, comparison).getbbox()


def test_font_and_wrap_support_kazakh_and_unsplit_words():
    face = font(42)
    missing = bytes(face.getmask("\u0378"))
    assert all(bytes(face.getmask(c)) != missing for c in "ӘәІіҢңҒғҮүҰұҚқӨөҺһ")
    word = "Сверхдлинный" * 8
    lines = wrapped(word, face, 500)
    assert "".join(lines) == word
    assert all(face.getlength(line) <= 500 for line in lines)
