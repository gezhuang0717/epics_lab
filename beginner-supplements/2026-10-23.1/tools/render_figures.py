#!/usr/bin/env python3
"""Render authored SVGs with the existing Qt runtime for figure inspection."""
import hashlib
import json
import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QRectF
from PySide6.QtGui import QGuiApplication, QImage, QPainter
from PySide6.QtSvg import QSvgRenderer

ROOT = Path(__file__).resolve().parents[1]

def main():
    app = QGuiApplication([])
    output = ROOT / "evidence/figure-review"
    output.mkdir(parents=True, exist_ok=True)
    sources = [ROOT / "assets/epics-path.svg", ROOT / "assets/voltage-and-uart.svg",
               ROOT / "evidence/offline-20261023-r2/debounce.svg",
               ROOT / "evidence/offline-20261023-r2/synthetic-frame.svg"]
    records = []
    for source in sources:
        renderer = QSvgRenderer(str(source))
        if not renderer.isValid():
            raise ValueError(str(source))
        size = renderer.defaultSize()
        img = QImage(size.width()*2, size.height()*2, QImage.Format_ARGB32)
        img.fill("white")
        painter = QPainter(img)
        renderer.render(painter, QRectF(0, 0, img.width(), img.height()))
        painter.end()
        target = output / (source.stem + ".png")
        if not img.save(str(target)):
            raise OSError(str(target))
        records.append({"source": str(source.relative_to(ROOT)), "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                        "render": str(target.relative_to(ROOT)), "render_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                        "pixels": [img.width(), img.height()]})
    (output / "RENDER_MANIFEST.json").write_text(json.dumps({"renderer": "existing PySide6 QtSvg, offscreen", "figures": records}, indent=2) + "\n")
    print(json.dumps({"figures_rendered": len(records), "hardware_accessed": False}))

if __name__ == "__main__":
    main()
