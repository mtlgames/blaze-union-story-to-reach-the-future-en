"""gen_gfx's clears and vertical text on synthetic images, and the tutorial pages (their art check needs the game files)."""
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import gen_gfx
import gfx
import sprite
import ygg

TUTORIAL = [lab for lab in gen_gfx.rows() if lab.startswith("2140@")]


def test_erase_takes_the_caption_and_leaves_white_art_beside_it():
    img = Image.new("RGBA", (60, 30), (255, 255, 255, 0))
    img.paste((0, 0, 0, 255), (5, 5, 40, 20))  # one black outline joins the caption and the art's lettering
    img.paste((253, 222, 65, 255), (8, 8, 18, 16))  # yellow caption
    img.paste((255, 255, 255, 255), (26, 8, 36, 16))  # white "Pow." of the card
    gen_gfx.draw(img, (5, 5, 16, 15), "cap", "")
    assert img.getpixel((12, 12))[3] == 0
    assert all(img.getpixel((x, y)) == (255, 255, 255, 255) for x in range(26, 36) for y in range(8, 16))


def test_cut_leaves_a_hole_that_under_fills_from_the_same_picture(monkeypatch):
    img = Image.new("RGBA", (60, 40), (200, 90, 90, 255))
    img.paste((10, 120, 200, 255), (12, 4, 14, 16))  # art the caption covers, whole in the copy 20 px below
    img.paste((10, 120, 200, 255), (12, 24, 14, 36))
    img.paste((0, 0, 0, 255), (6, 6, 24, 14))
    img.paste((253, 222, 65, 255), (8, 8, 22, 12))
    clean = img.crop((0, 20, 60, 40))
    monkeypatch.setattr(sprite, "image", lambda label: img)
    rows = [((2, 2, 30, 16), "cut", "", ""), ((2, 2, 30, 16), "under", "", ":2,22")]
    assert gen_gfx.english("x", rows[:1]).getpixel((12, 10))[3] == 0
    assert gen_gfx.english("x", rows).crop((0, 0, 60, 20)).tobytes() == clean.tobytes()


@pytest.mark.skipif(not (gfx.CPK / "02140.bin").is_file() or not ygg.ISO.is_file(), reason="needs work/cpk and rom/")
def test_tutorial_pages_keep_their_art():
    """Issue #10: outside every row's box a tutorial page keeps its bright pixels; only a caption's soft shadow goes."""
    lost = {}
    for lab in TUTORIAL:
        rows = gen_gfx.rows()[lab]
        if not any(r[1].startswith("cap") for r in rows):
            continue
        old, new = (np.asarray(i.convert("RGBA")).astype(int) for i in (sprite.image(lab), gen_gfx.english(lab, rows)))
        out = np.ones(old.shape[:2], bool)
        for (x, y, w, h), *_ in rows:
            out[y:y + h, x:x + w] = False
        bad = out & (old[..., 3] > 200) & (old[..., :3].max(axis=2) > 90) & (abs(old - new).max(axis=2) > 8)
        if bad.sum() > 50:  # a shadow over a white strip is grey: up to 42 px on 2140@763b0
            ys, xs = np.nonzero(bad)
            lost[lab] = int(bad.sum()), int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())
    assert len(TUTORIAL) == 42 and not lost


def test_tutorial_captions_fit_their_boxes():
    for lab in TUTORIAL:
        for (x, y, w, h), style, _, en in gen_gfx.rows()[lab]:
            assert x >= 0 and y >= 0 and x + w <= 320 and y + h <= 150, (lab, en)
            st = gen_gfx.STYLES[style]
            if en and "font" in st:
                lay = gen_gfx.text_layer(en, st, w, h)
                assert lay.width <= w and lay.height <= h + 2, (lab, en)  # text_layer pads 1 px above and below


def test_mirror_takes_the_other_side():
    img = Image.new("RGBA", (20, 4), (0, 0, 0, 0))
    img.paste(Image.new("RGBA", (3, 4), (9, 8, 7, 255)), (17, 0))  # art on the right edge
    gen_gfx.draw(img, (0, 0, 5, 4), "mirror", "")
    assert img.getpixel((0, 1)) == (9, 8, 7, 255) and img.getpixel((3, 1))[3] == 0


def test_inpaint_keeps_art_outside_letters():
    img = Image.new("RGBA", (12, 12), (200, 0, 0, 255))
    img.paste(Image.new("RGBA", (2, 2), (255, 255, 255, 255)), (5, 5))  # a white letter on red art
    gen_gfx.inpaint(img, (0, 0, 12, 12))
    assert all(abs(c - r) < 2 for c, r in zip(img.getpixel((5, 5)), (200, 0, 0, 255)))


def test_vertical_text_reads_down_and_hangs_from_the_top():
    img = Image.new("RGBA", (30, 180), (0, 0, 0, 0))
    gen_gfx.draw(img, (0, 0, 30, 180), "vbanner", "Short")
    bb = img.getbbox()
    assert bb[1] == 0 and bb[3] - bb[1] > bb[2] - bb[0]  # taller than wide, starts at the top
