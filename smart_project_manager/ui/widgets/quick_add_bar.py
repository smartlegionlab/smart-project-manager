# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLineEdit, QPushButton, QWidget
)

from smart_project_manager.ui import theme


class QuickAddBar(QWidget):
    submitted = pyqtSignal(str)

    def __init__(self, placeholder: str, parent=None):
        super().__init__(parent)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        self.input = QLineEdit()
        self.input.setPlaceholderText(placeholder)
        self.input.setClearButtonEnabled(True)
        self.input.returnPressed.connect(self._submit)
        layout.addWidget(self.input, 1)

        self.button = QPushButton("+ Add")
        self.button.setCursor(Qt.PointingHandCursor)
        self.button.setFlat(True)
        self.button.setStyleSheet(theme.flat_button_style("add"))
        self.button.clicked.connect(self._submit)
        layout.addWidget(self.button)

    def _submit(self):
        text = self.input.text().strip()
        if not text:
            return
        self.submitted.emit(text)
        self.input.clear()
        self.input.setFocus()

    def set_enabled_state(self, enabled: bool):
        self.input.setEnabled(enabled)
        self.button.setEnabled(enabled)

    def focus_input(self):
        if self.input.isEnabled():
            self.input.setFocus()
