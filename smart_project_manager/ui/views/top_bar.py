# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QPushButton, QWidget
)

from smart_project_manager.ui import theme


class TopBar(QWidget):
    overview_clicked = pyqtSignal()
    project_clicked = pyqtSignal()
    task_clicked = pyqtSignal()
    back_clicked = pyqtSignal()
    search_clicked = pyqtSignal()
    focus_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(40)
        self.setStyleSheet(f"""
            QWidget#topBar {{
                background-color: {theme.BACKGROUND};
                border-bottom: 1px solid {theme.SURFACE};
            }}
        """)
        self.setObjectName("topBar")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(4, 0, 4, 0)
        layout.setSpacing(6)

        self.btn_back = self._make_crumb("Back")
        self.btn_back.setToolTip("Back")
        self.btn_back.clicked.connect(self.back_clicked)
        layout.addWidget(self.btn_back)

        self.root_button = self._make_crumb("Overview")
        self.root_button.clicked.connect(self.overview_clicked)
        layout.addWidget(self.root_button)

        self.project_separator = self._make_separator()
        layout.addWidget(self.project_separator)

        self.project_button = self._make_crumb("")
        self.project_button.clicked.connect(self.project_clicked)
        layout.addWidget(self.project_button)

        self.task_separator = self._make_separator()
        layout.addWidget(self.task_separator)

        self.task_button = self._make_crumb("")
        self.task_button.clicked.connect(self.task_clicked)
        layout.addWidget(self.task_button)

        layout.addStretch()

        self.btn_search = QPushButton("Search")
        self.btn_search.setCursor(Qt.PointingHandCursor)
        self.btn_search.setFlat(True)
        self.btn_search.setStyleSheet(theme.flat_button_style("neutral"))
        self.btn_search.setToolTip("Search everything or run a command (Ctrl+K)")
        self.btn_search.clicked.connect(self.search_clicked)
        layout.addWidget(self.btn_search)

        self.btn_focus = QPushButton("Focus")
        self.btn_focus.setCursor(Qt.PointingHandCursor)
        self.btn_focus.setFlat(True)
        self.btn_focus.setCheckable(True)
        self.btn_focus.setStyleSheet(theme.flat_button_style("neutral"))
        self.btn_focus.setToolTip("Hide the navigation column (Ctrl+B)")
        self.btn_focus.clicked.connect(self.focus_clicked)
        layout.addWidget(self.btn_focus)

    def _make_crumb(self, text: str) -> QPushButton:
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
        return label

    def set_path(self, view: str, project_name: str = None, task_title: str = None):
        self.btn_back.setVisible(view != "overview")
        self.project_separator.setVisible(view in ("project", "task", "ideas"))
        self.project_button.setVisible(view in ("project", "task", "ideas"))
        self.task_separator.setVisible(view == "task")
        self.task_button.setVisible(view == "task")

        if view == "ideas":
            self.project_button.setText("Ideas")
            self.project_button.setEnabled(False)
        elif project_name:
            display = project_name
            if len(display) > 45:
                display = display[:42] + "..."
            self.project_button.setText(display)
            self.project_button.setEnabled(True)
        else:
            self.project_button.setText("")
            self.project_button.setEnabled(False)

        if view == "task" and task_title:
            display = task_title
            if len(display) > 50:
                display = display[:47] + "..."
            self.task_button.setText(display)
        else:
            self.task_button.setText("")

    def set_focus_mode(self, enabled: bool):
        self.btn_focus.blockSignals(True)
        self.btn_focus.setChecked(enabled)
        self.btn_focus.blockSignals(False)
        self.btn_focus.setText("Exit Focus" if enabled else "Focus")
