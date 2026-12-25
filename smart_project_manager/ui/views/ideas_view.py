# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme
from smart_project_manager.ui.widgets.idea_list_widget import IdeaListWidget
from smart_project_manager.ui.widgets.quick_add_bar import QuickAddBar


class IdeasView(QWidget):
    idea_selected = pyqtSignal(str)
    idea_activated = pyqtSignal(str)
    idea_edit_requested = pyqtSignal(str)
    idea_delete_requested = pyqtSignal(str)
    idea_task_requested = pyqtSignal(str)
    idea_project_requested = pyqtSignal(str)
    quick_add_requested = pyqtSignal(str)
    search_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 16)
        layout.setSpacing(10)

        header = QHBoxLayout()
        header.setSpacing(10)

        title_column = QVBoxLayout()
        title_column.setSpacing(2)
        self.title_label = QLabel("Ideas")
        self.title_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 22px; font-weight: bold; "
            f"background: transparent; }}"
        )
        title_column.addWidget(self.title_label)
        subtitle = QLabel("Capture first, organize later.")
        subtitle.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 12px; "
            f"background: transparent; }}"
        )
        title_column.addWidget(subtitle)
        header.addLayout(title_column, 1)

        self.btn_add = QPushButton("+ Add Idea")
        self.btn_add.setCursor(Qt.PointingHandCursor)
        self.btn_add.setFlat(True)
        self.btn_add.setStyleSheet(theme.flat_button_style("add"))
        self.btn_add.clicked.connect(lambda: self.quick_add.focus_input())
        header.addWidget(self.btn_add, 0, Qt.AlignTop)

        layout.addLayout(header)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search ideas...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.search_changed)
        layout.addWidget(self.search_input)

        self.idea_list = IdeaListWidget(self)
        self.idea_list.idea_selected.connect(self.idea_selected)
        self.idea_list.idea_activated.connect(self.idea_activated)
        self.idea_list.idea_edit_requested.connect(self.idea_edit_requested)
        self.idea_list.idea_delete_requested.connect(self.idea_delete_requested)
        self.idea_list.idea_task_requested.connect(self.idea_task_requested)
        self.idea_list.idea_project_requested.connect(self.idea_project_requested)
        layout.addWidget(self.idea_list, 1)

        self.quick_add = QuickAddBar("Capture an idea, press Enter")
        self.quick_add.submitted.connect(self.quick_add_requested)
        layout.addWidget(self.quick_add)

    def set_ideas(self, ideas, total_count: int = None, current_id: str = None):
        count = total_count if total_count is not None else len(ideas)
        self.title_label.setText(f"Ideas ({count})")
        self.idea_list.load_ideas(ideas)
        self.idea_list.set_current_id(current_id)
        if current_id:
            self.idea_list.scrollToItem(self.idea_list.currentItem())

    def set_search_text(self, text: str):
        if self.search_input.text() == text:
            return
        self.search_input.blockSignals(True)
        self.search_input.setText(text)
        self.search_input.blockSignals(False)

    def focus_quick_add(self):
        self.quick_add.focus_input()
