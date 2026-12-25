# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from datetime import date, datetime
from typing import Callable, List, Optional, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QCheckBox, QLabel, QMenu, QToolButton
)

from smart_project_manager.ui import theme


def make_checkbox(checked: bool, tooltip: str = "") -> QCheckBox:
    checkbox = QCheckBox()
    checkbox.setChecked(checked)
    checkbox.setCursor(Qt.PointingHandCursor)
    checkbox.setStyleSheet(theme.checkbox_style())
    if tooltip:
        checkbox.setToolTip(tooltip)
    return checkbox


def make_meta_label(
        text: str = "",
        color: str = theme.TEXT_MUTED,
        size: int = 11,
        bold: bool = False
) -> QLabel:
    label = QLabel(text)
    weight = "bold" if bold else "normal"
    label.setStyleSheet(
        f"QLabel {{ color: {color}; font-size: {size}px; font-weight: {weight}; "
        f"background: transparent; }}"
    )
    return label


def make_menu_button(actions: List[Tuple[str, Callable]], tooltip: str = "Actions") -> QToolButton:
    button = QToolButton()
    button.setText("...")
    button.setToolTip(tooltip)
    button.setCursor(Qt.PointingHandCursor)
    button.setFixedSize(24, 22)
    button.setStyleSheet(theme.menu_button_style())
    button.setPopupMode(QToolButton.InstantPopup)

    menu = QMenu(button)
    for text, callback in actions:
        action = menu.addAction(text)
        action.triggered.connect(lambda checked=False, cb=callback: cb())
    button.setMenu(menu)
    return button


def describe_due(due_date: Optional[str], completed: bool) -> Optional[Tuple[str, str]]:
    if not due_date:
        return None
    try:
        parsed = datetime.fromisoformat(due_date).date()
    except ValueError:
        return due_date, theme.TEXT_MUTED

    if completed:
        return parsed.strftime("Due %d %b"), theme.TEXT_FAINT

    days = (parsed - date.today()).days
    if days < 0:
        return f"Overdue {-days}d", theme.DANGER
    if days == 0:
        return "Due today", theme.WARNING
    if days == 1:
        return "Due tomorrow", theme.WARNING
    return parsed.strftime("Due %d %b"), theme.TEXT_MUTED
