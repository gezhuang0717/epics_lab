"""What all pages share."""
from pyqtgraph.Qt import QtGui, QtWidgets as W

from .theme import T
from .widgets import Align

HeaderMode = W.QHeaderView.ResizeMode


class Page(W.QWidget):
    title = ""

    def __init__(self, main):
        super().__init__()
        self.setObjectName("page")
        self.main, self.lab, self.hub, self.store = main, main.lab, main.hub, main.store
        self.box = W.QVBoxLayout(self)
        self.box.setContentsMargins(12, 12, 12, 12)
        self.box.setSpacing(10)
        self.build()

    def build(self):
        pass

    def refresh(self):
        pass

    def second(self, now):
        pass

    def shown(self):
        """Called when the operator opens the page."""


def table(columns, stretch=None):
    t = W.QTableWidget(0, len(columns))
    t.setHorizontalHeaderLabels(columns)
    t.verticalHeader().setVisible(False)
    t.setEditTriggers(W.QAbstractItemView.EditTrigger.NoEditTriggers)
    t.setSelectionBehavior(W.QAbstractItemView.SelectionBehavior.SelectRows)
    t.setAlternatingRowColors(True)
    head = t.horizontalHeader()
    head.setDefaultAlignment(Align.AlignLeft | Align.AlignVCenter)
    head.setSectionResizeMode(HeaderMode.ResizeToContents)
    if stretch is not None:
        head.setSectionResizeMode(stretch, HeaderMode.Stretch)
    return t


def cell(t, row, column, text, colour=None, align=None):
    item = t.item(row, column)
    if item is None:
        item = W.QTableWidgetItem()
        t.setItem(row, column, item)
    if item.text() != text:
        item.setText(text)
    item.setForeground(QtGui.QColor(colour or T.ink))
    if align:
        item.setTextAlignment(align)
