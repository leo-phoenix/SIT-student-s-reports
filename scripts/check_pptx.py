#!/usr/bin/env python3
"""Автопроверка презентации по формальным требованиям. Использование: python scripts/check_pptx.py file.pptx"""
import sys, re
from pptx import Presentation
from pptx.util import Pt

MIN_BODY, MAX_WORDS = 24, 90
def main(path):
    prs = Presentation(path); n = len(prs.slides); issues = []; stats = []
    print(f"Слайдов: {n}" + ("" if 15 <= n <= 25 else "  ⚠ ориентир 15–25"))
    for i, s in enumerate(prs.slides, 1):
        words = 0; small = set(); pics = 0; nums = False
        for sh in s.shapes:
            if sh.shape_type == 13: pics += 1
            if not sh.has_text_frame: continue
            for p in sh.text_frame.paragraphs:
                t = "".join(r.text for r in p.runs).strip()
                if i > 1 and re.fullmatch(r"\d{1,3}", t) and str(i) == t: nums = True
                words += len(t.split())
                for r in p.runs:
                    if r.font.size and r.font.size < Pt(18) and r.text.strip(): small.add(r.font.size.pt)
        if i == 1 and words < 3: issues.append("Титульный слайд: нет темы/автора")
        if i > 1 and not nums: issues.append(f"Слайд {i}: не найден номер")
        if small: issues.append(f"Слайд {i}: мелкий шрифт {sorted(small)} pt (<18)")
        if words > MAX_WORDS: issues.append(f"Слайд {i}: много текста ({words} слов > {MAX_WORDS})")
        stats.append((words, pics))
    print("Слайдов с изображениями:", sum(1 for w, p in stats if p), "из", n)
    print("\n".join(issues) if issues else "Формальных замечаний нет")
    print("Примечание: размер шрифта проверен только там, где он задан явно.")
if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
