# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from typing import Dict, List, Tuple

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QButtonGroup, QHBoxLayout, QPushButton, QWidget
)

from smart_project_manager.ui import theme


class FilterChipBar(QWidget):
    filter_changed = pyqtSignal(str)

    def __init__(self, options: List[Tuple[str, str]], current: str = None, parent=None):
        super().__init__(parent)
        self._labels = {}
        self._buttons = {}
        self._current = options[0][0] if options else ""

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self._group = QButtonGroup(self)
        self._group.setExclusive(True)

        for key, label in options:
            button = QPushButton(label)
            button.setCheckable(True)
            button.setCursor(Qt.PointingHandCursor)
            button.setStyleSheet(theme.filter_chip_style())
            button.clicked.connect(
                lambda checked, value=key: self._on_clicked(value, checked)
            )
            self._group.addButton(button)
            self._labels[key] = label
            self._buttons[key] = button
            layout.addWidget(button)

        layout.addStretch()
        self.set_current(current or self._current)

    def _on_clicked(self, key: str, checked: bool):
        if not checked:
            self._buttons[key].setChecked(True)
            return
        if key == self._current:
            return
        self._current = key
        self.filter_changed.emit(key)

    def set_current(self, key: str):
        if key not in self._buttons:
            return
        self._current = key
        for value, button in self._buttons.items():
            button.blockSignals(True)
            button.setChecked(value == key)
            button.blockSignals(False)

    def current_key(self) -> str:
        return self._current

    def set_counts(self, counts: Dict[str, int]):
        for key, button in self._buttons.items():
            button.setText(f"{self._labels[key]} {counts.get(key, 0)}")
