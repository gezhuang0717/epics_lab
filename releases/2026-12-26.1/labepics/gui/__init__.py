"""Operator screen. Works with PyQt6; PyQt5 is accepted too.

theme.py     colours and style sheet, dark and light
widgets.py   small live widgets: readings, switches, entry fields, plots
synoptic.py  the beamline drawing
pages.py     one class per page
window.py    the main window: header, side bar, pages, alarm book
"""
import importlib.util
import os

if "PYQTGRAPH_QT_LIB" not in os.environ:
    os.environ["PYQTGRAPH_QT_LIB"] = "PyQt6" if importlib.util.find_spec("PyQt6") else "PyQt5"

from .window import run  # noqa: E402  (the Qt choice above must come first)

__all__ = ["run"]
