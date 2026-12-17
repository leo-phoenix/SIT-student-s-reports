#!/usr/bin/env python3
"""Генерация презентации из JSON. Использование: python scripts/make_pptx.py in.json out.pptx
Требуется: pip install python-pptx"""
import json, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

BG, FG, ACC, ACC2 = RGBColor(255,255,255), RGBColor(0x1F,0x2A,0x37), RGBColor(0x0B,0x5C,0xAD), RGBColor(0xE8,0xF1,0xFA)
W, H = Inches(13.333), Inches(7.5)

def tb(slide, x, y, w, h, text, size, bold=False, color=FG, font="Calibri", align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    s = slide.shapes.add_textbox(x, y, w, h); tf = s.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = text
    r.font.size, r.font.bold, r.font.name = Pt(size), bold, font; r.font.color.rgb = color
    return s

def number(slide, n):
    tb(slide, W-Inches(1.2), H-Inches(0.7), Inches(1), Inches(0.5), str(n), 20, color=ACC, align=PP_ALIGN.RIGHT)

def base(prs, title):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.25), H); bar.fill.solid(); bar.fill.fore_color.rgb = ACC; bar.line.fill.background()
    tb(s, Inches(0.7), Inches(0.35), Inches(12), Inches(1.1), title, 36, True, ACC, anchor=MSO_ANCHOR.MIDDLE)
    return s

def diagram(s, blocks, top):
    n = len(blocks); gap = Inches(0.6); bw = (Inches(12) - gap*(n-1)) / n; x = Inches(0.7)
    for i, t in enumerate(blocks):
        b = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, int(x), top, int(bw), Inches(1.6)); b.fill.solid(); b.fill.fore_color.rgb = ACC2; b.line.color.rgb = ACC
        tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = t; r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = FG; r.font.name = "Calibri"
        if i < n-1:
            a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, int(x+bw+Inches(0.08)), top+Inches(0.55), int(gap-Inches(0.16)), Inches(0.5)); a.fill.solid(); a.fill.fore_color.rgb = ACC; a.line.fill.background()
        x += bw + gap

def main(src, dst):
    d = json.load(open(src, encoding="utf-8"))
    prs = Presentation(); prs.slide_width, prs.slide_height = W, H
    t = prs.slides.add_slide(prs.slide_layouts[6]); t.background.fill.solid(); t.background.fill.fore_color.rgb = ACC
    white = RGBColor(255,255,255)
    tb(t, Inches(0.8), Inches(1.6), Inches(11.7), Inches(2.4), d["title"], 44, True, white, anchor=MSO_ANCHOR.MIDDLE)
    tb(t, Inches(0.8), Inches(4.4), Inches(11.7), Inches(0.7), "Автор: " + d.get("author", ""), 28, color=white)
    if d.get("subtitle"): tb(t, Inches(0.8), Inches(5.2), Inches(11.7), Inches(1.2), d["subtitle"], 24, color=white)
    for i, sd in enumerate(d["slides"], start=2):
        s = base(prs, sd["title"]); top = Inches(1.7)
        if sd.get("diagram"): diagram(s, sd["diagram"], top); top += Inches(2.0)
        if sd.get("image"):
            try: s.shapes.add_picture(sd["image"], Inches(7.2), top, width=Inches(5.6))
            except Exception as e: print("Нет изображения:", sd["image"], e)
        bw = Inches(6.4) if sd.get("image") else Inches(12)
        if sd.get("bullets"):
            box = s.shapes.add_textbox(Inches(0.7), top, bw, Inches(4.5)); tf = box.text_frame; tf.word_wrap = True
            for j, b in enumerate(sd["bullets"][:6]):
                p = tf.paragraphs[0] if j == 0 else tf.add_paragraph(); p.space_after = Pt(10)
                r = p.add_run(); r.text = "• " + b; r.font.size = Pt(26); r.font.name = "Calibri"; r.font.color.rgb = FG
            top += Inches(0.75) * min(len(sd["bullets"]), 6)
        if sd.get("code"):
            c = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), top, Inches(12), H-top-Inches(0.9)); c.fill.solid(); c.fill.fore_color.rgb = RGBColor(0x14,0x1B,0x26); c.line.fill.background()
            tf = c.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
            for j, line in enumerate(sd["code"].split("\n")):
                p = tf.paragraphs[0] if j == 0 else tf.add_paragraph(); p.alignment = PP_ALIGN.LEFT
                r = p.add_run(); r.text = line; r.font.size = Pt(18); r.font.name = "Consolas"; r.font.color.rgb = RGBColor(0xE6,0xED,0xF3)
        if sd.get("caption"): tb(s, Inches(0.7), H-Inches(0.8), Inches(10), Inches(0.5), sd["caption"], 18, color=ACC)
        if sd.get("notes"): s.notes_slide.notes_text_frame.text = sd["notes"]
        number(s, i)
    prs.save(dst); print("Сохранено:", dst, "слайдов:", len(prs.slides))

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
