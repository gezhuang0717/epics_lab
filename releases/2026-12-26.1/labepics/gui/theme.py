"""Colours. Widgets read T.<name> when they draw, so switching the theme needs no restart.

Rule: colour carries meaning. Grey = idle, blue = active, amber/red = alarm,
purple = no valid data. Nothing is coloured just for decoration.
"""

DARK = dict(bg="#0f161d", panel="#17212b", raised="#1f2c38", line="#2c3b49", ink="#e6edf3", soft="#93a4b3",
            active="#2f9bd8", active_ink="#ffffff", minor="#f0a030", major="#ef5350", invalid="#c77ddb", plot="#121b23",
            curves=["#4fb3e8", "#ff8a80", "#7fd1a5", "#f2c063", "#b79be8", "#5fd4d0", "#e88fc0", "#b8c46a"])
LIGHT = dict(bg="#e8ecef", panel="#f8fafb", raised="#ffffff", line="#cad3da", ink="#1b2730", soft="#5a6975",
             active="#1b6fa3", active_ink="#ffffff", minor="#a85f00", major="#c62828", invalid="#8e24aa", plot="#ffffff",
             curves=["#1565c0", "#d1495b", "#2e7d5b", "#8a5a00", "#6a4c93", "#00838f", "#ad3f7f", "#6b7a1e"])
MONO = "'DejaVu Sans Mono', Menlo, Consolas, 'Noto Sans Mono', monospace"


class Theme:
    def __init__(self):
        self.use("dark")

    def use(self, name):
        self.name = name
        self.__dict__.update(DARK if name == "dark" else LIGHT)

    def severity(self, s):
        """Text colour for an EPICS severity; 4 = not connected."""
        return (self.ink, self.minor, self.major, self.invalid, self.invalid)[s]


T = Theme()


def style():
    return f"""
* {{ font-size: 13px; color: {T.ink}; }}
QMainWindow, QDialog, #page {{ background: {T.bg}; }}
#side {{ background: {T.panel}; border-right: 1px solid {T.line}; }}
#head {{ background: {T.panel}; border-bottom: 1px solid {T.line}; }}
#card {{ background: {T.panel}; border: 1px solid {T.line}; border-radius: 6px; }}
#heading {{ font-size: 14px; font-weight: 600; }}
#title {{ font-size: 18px; font-weight: 600; }}
#soft {{ color: {T.soft}; }}
QToolTip {{ background: {T.raised}; color: {T.ink}; border: 1px solid {T.line}; }}
QPushButton {{ background: {T.raised}; border: 1px solid {T.line}; border-radius: 4px; padding: 5px 12px; }}
QPushButton:hover {{ border-color: {T.soft}; }}
QPushButton:focus {{ border-color: {T.active}; }}
QPushButton:checked {{ background: {T.active}; border-color: {T.active}; color: {T.active_ink}; }}
QPushButton:disabled {{ color: {T.soft}; }}
#nav {{ text-align: left; border: none; background: transparent; padding: 9px 14px; font-size: 14px; border-radius: 4px; }}
#nav:hover {{ background: {T.raised}; }}
#nav:checked {{ background: {T.active}; color: {T.active_ink}; font-weight: 600; }}
#name {{ text-align: left; border: none; background: transparent; padding: 2px 0; }}
#name:hover {{ color: {T.active}; }}
#stop {{ background: #c62828; border-color: #8e1c1c; color: white; font-size: 15px; font-weight: 700; padding: 9px 22px; }}
#stop:hover {{ background: #a81f1f; }}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {{ background: {T.raised}; border: 1px solid {T.line}; border-radius: 4px; padding: 4px 6px; }}
QLineEdit:focus {{ border: 1px solid {T.active}; }}
QLineEdit:disabled {{ color: {T.soft}; }}
QComboBox QAbstractItemView {{ background: {T.raised}; selection-background-color: {T.active}; }}
QListWidget, QTableWidget {{ background: {T.panel}; border: 1px solid {T.line}; border-radius: 4px; gridline-color: {T.line};
    alternate-background-color: {T.raised}; selection-background-color: {T.active}; selection-color: {T.active_ink}; }}
QListWidget::item {{ padding: 3px 4px; }}
QTableWidget::item {{ padding: 0 6px; }}
QHeaderView {{ background: {T.raised}; border: none; }}
QHeaderView::section {{ background: {T.raised}; color: {T.soft}; border: none; border-right: 1px solid {T.line};
    border-bottom: 1px solid {T.line}; padding: 5px 8px; }}
QTableCornerButton::section {{ background: {T.raised}; border: none; }}
QScrollArea {{ background: {T.bg}; border: none; }}
QScrollBar:vertical {{ background: {T.bg}; width: 11px; }}
QScrollBar::handle:vertical {{ background: {T.line}; border-radius: 5px; min-height: 30px; }}
QScrollBar:horizontal {{ background: {T.bg}; height: 11px; }}
QScrollBar::handle:horizontal {{ background: {T.line}; border-radius: 5px; min-width: 30px; }}
QScrollBar::add-line, QScrollBar::sub-line {{ width: 0; height: 0; }}
"""
