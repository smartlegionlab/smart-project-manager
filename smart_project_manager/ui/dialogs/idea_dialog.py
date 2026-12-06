# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from datetime import datetime

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit,
    QMessageBox, QFrame
)
from PyQt5.QtCore import Qt

from smart_project_manager.core.models.idea import Idea


IDEA_TEXT_MAX_LENGTH = 500


class IdeaDialog(QDialog):

    def __init__(self, parent=None, idea: Idea = None):
        super().__init__(parent)
        self.is_edit_mode = idea is not None
        self.idea = idea

        self.setWindowTitle('Edit Idea' if self.is_edit_mode else 'New Idea')
        self.setMinimumWidth(460)

        self.layout = QVBoxLayout(self)
        self.layout.setSpacing(10)
        self.layout.setContentsMargins(14, 14, 14, 14)

        text_group = QFrame()
        text_group.setFrameStyle(QFrame.StyledPanel)
        text_layout = QVBoxLayout(text_group)
        text_layout.setContentsMargins(10, 10, 10, 10)
        text_layout.setSpacing(4)

        self.text_label = QLabel('Idea:')
        text_layout.addWidget(self.text_label)

        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText("Enter a short note for the future")
        self.text_input.setMaximumHeight(160)
        if idea:
            self.text_input.setText(idea.text)
        self.text_input.textChanged.connect(self.update_text_counter)
        text_layout.addWidget(self.text_input)

        self.text_counter = QLabel()
        self.text_counter.setAlignment(Qt.AlignRight)
        text_layout.addWidget(self.text_counter)

        self.layout.addWidget(text_group)

        self.date_label = QLabel()
        self.date_label.setStyleSheet("color: #8b94a3; font-size: 11px; font-style: italic;")
        self.layout.addWidget(self.date_label)

        self.layout.addStretch()

        button_layout = QHBoxLayout()

        self.cancel_button = QPushButton('Cancel')
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)

        button_layout.addStretch()

        button_text = 'Update' if self.is_edit_mode else 'Create'
        self.submit_button = QPushButton(button_text)
        self.submit_button.setDefault(True)
        self.submit_button.setStyleSheet(
            "background-color: #007acc; color: white; padding: 6px 18px; border-radius: 4px;"
        )
        self.submit_button.clicked.connect(self.accept)
        button_layout.addWidget(self.submit_button)

        self.layout.addLayout(button_layout)

        self.update_date_label()
        self.update_text_counter()
        self.text_input.setFocus()

    def update_date_label(self):
        if self.idea and self.idea.created_at:
            try:
                dt = datetime.fromisoformat(self.idea.created_at.replace('Z', '+00:00'))
                self.date_label.setText(f"Created: {dt.strftime('%d %b %Y %H:%M')}")
                return
            except Exception:
                pass
        self.date_label.setText("Created: today")

    def update_text_counter(self):
        current_length = len(self.text_input.toPlainText())
        remaining = IDEA_TEXT_MAX_LENGTH - current_length
        self.text_counter.setText(
            f"{current_length}/{IDEA_TEXT_MAX_LENGTH} characters"
        )

        if remaining <= 20:
            self.text_counter.setStyleSheet("color: #ff6b6b; font-size: 10px; font-weight: bold;")
        elif remaining <= 60:
            self.text_counter.setStyleSheet("color: #ffa726; font-size: 10px;")
        else:
            self.text_counter.setStyleSheet("color: #888; font-size: 10px;")

    def get_idea_data(self) -> dict:
        return {
            'text': self.text_input.toPlainText().strip()
        }

    def accept(self):
        data = self.get_idea_data()

        if not data['text']:
            QMessageBox.warning(self, 'Error', 'Idea text is required')
            return

        if len(data['text']) > IDEA_TEXT_MAX_LENGTH:
            QMessageBox.warning(
                self, 'Idea Too Long',
                f'Idea cannot exceed {IDEA_TEXT_MAX_LENGTH} characters.\n'
                f'Current length: {len(data["text"])} characters.'
            )
            return

        super().accept()
