# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QPushButton, QWidget
)

from smart_project_manager.ui import theme


class BreadcrumbBar(QWidget):
    projects_clicked = pyqtSignal()
    project_clicked = pyqtSignal()
    task_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(32)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(2, 0, 2, 0)
        layout.setSpacing(6)

        self.projects_button = self._make_button("Projects")
        self.projects_button.clicked.connect(self.projects_clicked)
        layout.addWidget(self.projects_button)

        self.project_separator = self._make_separator()
        layout.addWidget(self.project_separator)

        self.project_button = self._make_button("No project selected")
        self.project_button.clicked.connect(self.project_clicked)
        layout.addWidget(self.project_button)

        self.task_separator = self._make_separator()
        layout.addWidget(self.task_separator)

        self.task_button = self._make_button("")
        self.task_button.clicked.connect(self.task_clicked)
        layout.addWidget(self.task_button)

        layout.addStretch()

        self.right_container = QWidget()
        self.right_layout = QHBoxLayout(self.right_container)
        self.right_layout.setContentsMargins(0, 0, 0, 0)
        self.right_layout.setSpacing(6)
        layout.addWidget(self.right_container)

    def _make_button(self, text: str) -> QPushButton:
        button = QPushButton(text)
        button.setCursor(Qt.PointingHandCursor)
        button.setFlat(True)
        button.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                border: none;
                color: {theme.TEXT_SECONDARY};
                font-size: 12px;
                font-weight: bold;
                padding: 2px 4px;
                text-align: left;
            }}
            QPushButton:hover {{
                color: {theme.ACCENT};
            }}
            QPushButton:disabled {{
                color: {theme.TEXT_FAINT};
            }}
        """)
        return button

    def _make_separator(self) -> QLabel:
        label = QLabel(">")
        label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 11px; background: transparent; }}"
        )
        label.setAlignment(Qt.AlignCenter)
        return label

    def add_right_widget(self, widget: QWidget):
        self.right_layout.addWidget(widget)

    def set_path(self, project_name: str = None, task_title: str = None):
        if project_name:
            self.project_button.setText(project_name)
            self.project_button.setEnabled(True)
        else:
            self.project_button.setText("No project selected")
            self.project_button.setEnabled(False)

        has_task = bool(task_title)
        self.task_separator.setVisible(has_task)
        self.task_button.setVisible(has_task)
        if has_task:
            display = task_title
            if len(display) > 60:
                display = display[:57] + "..."
            self.task_button.setText(display)

        self.projects_button.setToolTip("Show all projects")
        self.project_button.setToolTip("Show project tasks")
        self.task_button.setToolTip("Show task details")
