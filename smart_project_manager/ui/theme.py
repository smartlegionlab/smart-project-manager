# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
BACKGROUND = "#14171b"
SURFACE = "#1c1f24"
SURFACE_RAISED = "#23262c"
SURFACE_HOVER = "#2a2e35"
BORDER = "#2f343d"
BORDER_STRONG = "#3d434d"

TEXT = "#eef1f5"
TEXT_SECONDARY = "#b8bec7"
TEXT_MUTED = "#8b94a3"
TEXT_FAINT = "#5f6670"

ACCENT = "#4a90e2"
ACCENT_HOVER = "#5b9be8"
ACCENT_PRESSED = "#3d7bc4"
ACCENT_SOFT = "#22334a"
ACCENT_BORDER = "#2f4a6b"

SUCCESS = "#43b581"
SUCCESS_HOVER = "#4fc78f"
WARNING = "#d9a441"
WARNING_HOVER = "#e5b356"
DANGER = "#d9534f"
DANGER_HOVER = "#e0625e"

PRIORITY_COLORS = {1: DANGER, 2: WARNING, 3: SUCCESS}
PRIORITY_LABELS = {1: "High", 2: "Medium", 3: "Low"}

PROJECT_STATUS_COLORS = {
    "Completed": "#2e7d32",
    "In Progress": SUCCESS,
    "Active": "#2a6fb0",
    "Started": "#b07a1e",
    "Not Started": "#3a3f48",
}


def app_style() -> str:
    return f"""
        QMainWindow {{
            background-color: {BACKGROUND};
        }}
        QWidget {{
            color: {TEXT};
            font-family: Arial;
            font-size: 12px;
        }}
        QSplitter::handle {{
            background-color: {BACKGROUND};
        }}
        QSplitter::handle:horizontal {{
            width: 8px;
        }}
        QSplitter::handle:vertical {{
            height: 8px;
        }}
        QMenu {{
            background-color: {SURFACE_RAISED};
            border: 1px solid {BORDER};
            border-radius: 4px;
            padding: 4px;
        }}
        QMenu::item {{
            padding: 6px 26px 6px 12px;
            border-radius: 4px;
            color: {TEXT};
        }}
        QMenu::item:selected {{
            background-color: {ACCENT_SOFT};
            color: {TEXT};
        }}
        QMenu::item:disabled {{
            color: {TEXT_FAINT};
        }}
        QMenu::separator {{
            height: 1px;
            background-color: {BORDER};
            margin: 4px 8px;
        }}
        QToolTip {{
            background-color: {SURFACE_RAISED};
            color: {TEXT};
            border: 1px solid {BORDER};
            border-radius: 4px;
            padding: 4px 6px;
        }}
        QLineEdit {{
            background-color: {SURFACE};
            border: 1px solid {BORDER};
            border-radius: 4px;
            padding: 5px 10px;
            font-size: 12px;
            color: {TEXT};
            selection-background-color: {ACCENT};
            selection-color: #ffffff;
        }}
        QLineEdit:focus {{
            border: 1px solid {ACCENT};
        }}
        QLineEdit:disabled {{
            background-color: {SURFACE};
            color: {TEXT_FAINT};
        }}
        QScrollBar:vertical {{
            background: transparent;
            width: 10px;
            margin: 0;
        }}
        QScrollBar::handle:vertical {{
            background: {BORDER_STRONG};
            min-height: 24px;
            border-radius: 5px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: #4a5260;
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0;
        }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
            background: transparent;
        }}
        QScrollBar:horizontal {{
            background: transparent;
            height: 10px;
            margin: 0;
        }}
        QScrollBar::handle:horizontal {{
            background: {BORDER_STRONG};
            min-width: 24px;
            border-radius: 5px;
        }}
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
            width: 0;
        }}
        QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
            background: transparent;
        }}
    """


def flat_button_style(role: str = "neutral") -> str:
    palette = {
        "add": (SUCCESS, SUCCESS_HOVER),
        "neutral": (SURFACE_RAISED, SURFACE_HOVER),
        "accent": (ACCENT, ACCENT_HOVER),
        "warning": (WARNING, WARNING_HOVER),
        "danger": (DANGER, DANGER_HOVER),
        "ghost": ("transparent", SURFACE_RAISED),
    }
    background, hover = palette.get(role, palette["neutral"])
    foreground = "#ffffff"
    if role == "warning":
        foreground = "#14171b"
    return f"""
        QPushButton {{
            background-color: {background};
            color: {foreground};
            font-weight: bold;
            font-size: 11px;
            padding: 5px 12px;
            border: none;
            border-radius: 4px;
        }}
        QPushButton:hover {{
            background-color: {hover};
        }}
        QPushButton:pressed {{
            background-color: {BORDER};
        }}
        QPushButton:disabled {{
            background-color: {SURFACE};
            color: {TEXT_FAINT};
        }}
    """


def menu_button_style() -> str:
    return f"""
        QToolButton {{
            background: transparent;
            color: {TEXT_MUTED};
            border: none;
            border-radius: 4px;
            padding: 0px;
            font-size: 13px;
            font-weight: bold;
        }}
        QToolButton:hover {{
            background-color: {SURFACE_HOVER};
            color: {TEXT};
        }}
        QToolButton::menu-indicator {{
            image: none;
            width: 0;
        }}
    """


def badge_style(color: str) -> str:
    return f"""
        QLabel {{
            background-color: {color};
            color: #ffffff;
            padding: 3px 10px;
            border-radius: 9px;
            font-weight: bold;
            font-size: 10px;
        }}
    """


def checkbox_style() -> str:
    return f"""
        QCheckBox {{
            background: transparent;
            spacing: 0px;
        }}
        QCheckBox::indicator {{
            width: 16px;
            height: 16px;
            border-radius: 4px;
            border: 1px solid {BORDER_STRONG};
            background-color: {SURFACE_RAISED};
        }}
        QCheckBox::indicator:hover {{
            border: 1px solid {TEXT_MUTED};
        }}
        QCheckBox::indicator:checked {{
            background-color: {SUCCESS};
            border: 1px solid {SUCCESS};
        }}
    """


def progress_bar_style(
        color: str,
        background: str = SURFACE_RAISED,
        border: str = None
) -> str:
    border_rule = f"border: 1px solid {border};" if border else "border: none;"
    return f"""
        QProgressBar {{
            {border_rule}
            border-radius: 3px;
            background-color: {background};
        }}
        QProgressBar::chunk {{
            background-color: {color};
            border-radius: 2px;
        }}
    """


def row_style(object_name: str, selected: bool) -> str:
    if selected:
        return f"""
            QWidget#{object_name} {{
                background-color: {ACCENT_SOFT};
                border-left: 3px solid {ACCENT};
                border-radius: 4px;
            }}
        """
    return f"""
        QWidget#{object_name} {{
            background-color: transparent;
            border-left: 3px solid transparent;
            border-radius: 4px;
        }}
        QWidget#{object_name}:hover {{
            background-color: {SURFACE_RAISED};
        }}
    """


def filter_chip_style() -> str:
    return f"""
        QPushButton {{
            background-color: transparent;
            color: {TEXT_MUTED};
            border: 1px solid transparent;
            border-radius: 9px;
            padding: 2px 10px;
            font-size: 11px;
            font-weight: bold;
        }}
        QPushButton:hover {{
            background-color: {SURFACE_RAISED};
            color: {TEXT};
        }}
        QPushButton:checked {{
            background-color: {ACCENT_SOFT};
            color: {ACCENT};
            border: 1px solid {ACCENT_BORDER};
        }}
    """
