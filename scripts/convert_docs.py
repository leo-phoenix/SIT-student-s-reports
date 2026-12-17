#!/usr/bin/env python3
"""Конвертация docx/pptx/pdf в Markdown, чтобы агент мог их читать.
Использование: python scripts/convert_docs.py <вход или папка> [выход.md]
Пакеты: pip install markitdown[docx,pptx,pdf]  (или установлен pandoc)"""
import sys, subprocess, shutil
from pathlib import Path

EXT = {".docx", ".pptx", ".pdf"}

def convert(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    try:
        from markitdown import MarkItDown
        dst.write_text(MarkItDown().convert(str(src)).text_content, encoding="utf-8")
    except ImportError:
        if src.suffix == ".docx" and shutil.which("pandoc"):
            subprocess.run(["pandoc", str(src), "-t", "gfm", "-o", str(dst)], check=True)
        else:
            sys.exit("Установите: pip install 'markitdown[docx,pptx,pdf]'")
    print(f"OK {src} -> {dst}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    if src.is_dir():
        for f in src.rglob("*"):
            if f.suffix.lower() in EXT:
                convert(f, f.with_suffix(".md"))
    else:
        convert(src, Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".md"))
