# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from typing import Optional

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout
)

from smart_project_manager.ui import theme


class ConfirmDialog(QDialog):
    def __init__(
            self,
            parent=None,
            title: str = "Confirm",
            message: str = "",
            details: Optional[str] = None,
            require_text: Optional[str] = None,
            confirm_label: str = "Delete"
    ):
        super().__init__(parent)
        self.require_text = require_text
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumWidth(480)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {theme.BACKGROUND};
            }}
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 16)
        layout.setSpacing(10)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 16px; font-weight: bold; "
            f"background: transparent; }}"
        )
        layout.addWidget(title_label)

        message_label = QLabel(message)
        message_label.setWordWrap(True)
        message_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_SECONDARY}; font-size: 12px; "
            f"background: transparent; }}"
        )
        layout.addWidget(message_label)

        if details:
            details_label = QLabel(details)
            details_label.setWordWrap(True)
            details_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
            details_label.setStyleSheet(
                f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 11px; "
                f"background-color: {theme.SURFACE}; border-radius: 4px; "
                f"padding: 8px; }}"
            )
            layout.addWidget(details_label)

        self.require_input = None
        if require_text:
            hint = QLabel(f'Type "{require_text}" to confirm:')
            hint.setStyleSheet(
                f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 11px; "
                f"background: transparent; }}"
            )
            layout.addWidget(hint)

            self.require_input = QLineEdit()
            self.require_input.setPlaceholderText(require_text)
            self.require_input.textChanged.connect(self._update_confirm_state)
            layout.addWidget(self.require_input)

        buttons = QHBoxLayout()
        buttons.setSpacing(8)
        buttons.addStretch()

        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.setCursor(Qt.PointingHandCursor)
        self.cancel_button.setStyleSheet(theme.flat_button_style("neutral"))
        self.cancel_button.clicked.connect(self.reject)
        buttons.addWidget(self.cancel_button)

        self.confirm_button = QPushButton(confirm_label)
        self.confirm_button.setCursor(Qt.PointingHandCursor)
        self.confirm_button.setStyleSheet(theme.flat_button_style("danger"))
        self.confirm_button.clicked.connect(self.accept)
        self.confirm_button.setEnabled(not require_text)
        buttons.addWidget(self.confirm_button)

        layout.addLayout(buttons)

        if self.require_input:
            self.require_input.setFocus()
            self.confirm_button.setDefault(True)
        else:
            self.cancel_button.setDefault(True)
            self.cancel_button.setFocus()

    def _update_confirm_state(self):
        if not self.require_input:
            return
        self.confirm_button.setEnabled(
            self.require_input.text().strip() == self.require_text
        )


def confirm_destructive(
        parent,
        title: str,
        message: str,
        details: Optional[str] = None,
        require_text: Optional[str] = None,
        confirm_label: str = "Delete"
) -> bool:
    dialog = ConfirmDialog(
        parent=parent,
        title=title,
        message=message,
        details=details,
        require_text=require_text,
        confirm_label=confirm_label
    )
    return dialog.exec_() == QDialog.Accepted
