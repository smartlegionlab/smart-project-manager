# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from datetime import datetime

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme
from smart_project_manager.ui.widgets import common
from smart_project_manager.ui.widgets.filter_chip_bar import FilterChipBar
from smart_project_manager.ui.widgets.panel_header import PanelHeader
from smart_project_manager.ui.widgets.quick_add_bar import QuickAddBar
from smart_project_manager.ui.widgets.subtask_list_widget import SubtaskListWidget


class TaskInspector(QWidget):
    close_requested = pyqtSignal()
    toggle_requested = pyqtSignal(str)
    edit_requested = pyqtSignal(str)
    delete_requested = pyqtSignal(str)
    subtask_toggled = pyqtSignal(str)
    subtask_activated = pyqtSignal(str)
    subtask_edit_requested = pyqtSignal(str)
    subtask_delete_requested = pyqtSignal(str)
    subtask_quick_add_requested = pyqtSignal(str)
    subtask_filter_changed = pyqtSignal(str)
    subtask_search_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.task_id = None
        self.manager = None
        self.setMinimumWidth(320)
        self.setStyleSheet(f"""
            QWidget#taskInspector {{
                background-color: {theme.SURFACE};
                border-left: 1px solid {theme.BORDER};
            }}
        """)
        self.setObjectName("taskInspector")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 12, 12)
        layout.setSpacing(8)

        self.section_header = PanelHeader("TASK")
        layout.addWidget(self.section_header)

        top_line = QHBoxLayout()
        top_line.setSpacing(8)

        self.title_label = QLabel("Task")
        self.title_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 15px; font-weight: bold; "
            f"background: transparent; }}"
        )
        self.title_label.setWordWrap(True)
        top_line.addWidget(self.title_label, 1)

        self.btn_close = QPushButton("x")
        self.btn_close.setCursor(Qt.PointingHandCursor)
        self.btn_close.setFlat(True)
        self.btn_close.setFixedSize(22, 22)
        self.btn_close.setToolTip("Close inspector (Esc)")
        self.btn_close.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {theme.TEXT_MUTED};
                border: none;
                border-radius: 4px;
                font-size: 11px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {theme.SURFACE_HOVER};
                color: {theme.TEXT};
            }}
        """)
        self.btn_close.clicked.connect(self.close_requested)
        top_line.addWidget(self.btn_close, 0, Qt.AlignTop)
        layout.addLayout(top_line)

        meta_line = QHBoxLayout()
        meta_line.setSpacing(8)
        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet(theme.badge_style(theme.BORDER_STRONG))
        meta_line.addWidget(self.status_label, 0, Qt.AlignLeft)

        self.priority_label = QLabel("")
        self.priority_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; font-weight: bold; background: transparent; }}"
        )
        meta_line.addWidget(self.priority_label)

        self.due_label = QLabel("")
        self.due_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; background: transparent; }}"
        )
        meta_line.addWidget(self.due_label)
        meta_line.addStretch()
        layout.addLayout(meta_line)

        self.description_label = QLabel("")
        self.description_label.setWordWrap(True)
        self.description_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_SECONDARY}; font-size: 11px; "
            f"background: transparent; }}"
        )
        layout.addWidget(self.description_label)

        self.progress_label = QLabel("")
        self.progress_label.setStyleSheet(
            f"QLabel {{ color: {theme.ACCENT}; font-size: 11px; font-weight: bold; "
            f"background: transparent; }}"
        )
        layout.addWidget(self.progress_label)

        actions = QHBoxLayout()
        actions.setSpacing(6)
        self.btn_toggle = QPushButton("Mark Complete")
        self.btn_toggle.setCursor(Qt.PointingHandCursor)
        self.btn_toggle.setFlat(True)
        self.btn_toggle.setStyleSheet(theme.flat_button_style("add"))
        self.btn_toggle.clicked.connect(self._on_toggle)
        actions.addWidget(self.btn_toggle)

        self.btn_edit = QPushButton("Edit")
        self.btn_edit.setCursor(Qt.PointingHandCursor)
        self.btn_edit.setFlat(True)
        self.btn_edit.setStyleSheet(theme.flat_button_style("warning"))
        self.btn_edit.clicked.connect(self._on_edit)
        actions.addWidget(self.btn_edit)

        self.btn_delete = QPushButton("Delete")
        self.btn_delete.setCursor(Qt.PointingHandCursor)
        self.btn_delete.setFlat(True)
        self.btn_delete.setStyleSheet(theme.flat_button_style("danger"))
        self.btn_delete.clicked.connect(self._on_delete)
        actions.addWidget(self.btn_delete)
        actions.addStretch()
        layout.addLayout(actions)

        divider = QWidget()
        divider.setFixedHeight(1)
        divider.setStyleSheet(f"background-color: {theme.BORDER};")
        layout.addWidget(divider)

        subtasks_header = QHBoxLayout()
        subtasks_header.setSpacing(6)
        self.subtasks_label = QLabel("SUBTASKS")
        self.subtasks_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 10px; font-weight: bold; "
            f"background: transparent; }}"
        )
        subtasks_header.addWidget(self.subtasks_label)
        subtasks_header.addStretch()
        layout.addLayout(subtasks_header)

        self.filter_bar = FilterChipBar(
            [("all", "All"), ("active", "Active"), ("done", "Done")],
            "all"
        )
        self.filter_bar.filter_changed.connect(self.subtask_filter_changed)
        layout.addWidget(self.filter_bar)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search subtasks...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.subtask_search_changed)
        layout.addWidget(self.search_input)

        self.subtask_list = SubtaskListWidget(self)
        self.subtask_list.subtask_toggled.connect(self.subtask_toggled)
        self.subtask_list.subtask_activated.connect(self.subtask_activated)
        self.subtask_list.subtask_edit_requested.connect(self.subtask_edit_requested)
        self.subtask_list.subtask_delete_requested.connect(self.subtask_delete_requested)
        self.subtask_list.setContextMenuPolicy(Qt.CustomContextMenu)
        layout.addWidget(self.subtask_list, 1)

        self.subtask_quick_add = QuickAddBar("Add subtask and press Enter")
        self.subtask_quick_add.submitted.connect(self.subtask_quick_add_requested)
        layout.addWidget(self.subtask_quick_add)

    def set_task(self, task, manager, subtasks, filter_key: str, counts: dict):
        self.task_id = task.id if task else None
        self.manager = manager
        self.set_subtasks(subtasks, filter_key, counts)

        if not task:
            self.clear()
            return

        self.title_label.setText(task.title)
        self.enable_actions(True)
        self.description_label.setText(task.description or "")
        self.description_label.setVisible(bool(task.description))

        priority_text = theme.PRIORITY_LABELS.get(task.priority, "")
        priority_color = theme.PRIORITY_COLORS.get(task.priority, theme.TEXT_MUTED)
        self.priority_label.setText(f"Priority: {priority_text}")
        self.priority_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; color: {priority_color}; font-weight: bold; "
            f"background: transparent; }}"
        )

        due = common.describe_due(task.due_date, task.completed)
        if due:
            due_text, due_color = due
            self.due_label.setText(due_text)
            self.due_label.setStyleSheet(
                f"QLabel {{ font-size: 11px; color: {due_color}; font-weight: bold; "
                f"background: transparent; }}"
            )
        else:
            self.due_label.setText("No due date")
            self.due_label.setStyleSheet(
                f"QLabel {{ font-size: 11px; color: {theme.TEXT_FAINT}; "
                f"background: transparent; }}"
            )

        all_subtasks = manager.get_subtasks_by_task(task.id) if manager else []
        if all_subtasks:
            completed = sum(1 for subtask in all_subtasks if subtask.completed)
            progress = manager.get_task_progress(task.id)
            self.progress_label.setText(
                f"Progress: {completed}/{len(all_subtasks)}  ({progress:.0f}%)"
            )
        else:
            progress = manager.get_task_progress(task.id) if manager else 0
            self.progress_label.setText(f"Progress: {progress:.0f}%")

        if task.completed:
            self.status_label.setText("Completed")
            self.status_label.setStyleSheet(
                theme.badge_style(theme.PROJECT_STATUS_COLORS["Completed"])
            )
            self.btn_toggle.setText("Mark Pending")
        else:
            self.status_label.setText("Pending")
            self.status_label.setStyleSheet(theme.badge_style("#b07a1e"))
            self.btn_toggle.setText("Mark Complete")

    def set_subtasks(self, subtasks, filter_key: str, counts: dict):
        self.filter_bar.blockSignals(True)
        self.filter_bar.set_current(filter_key)
        self.filter_bar.set_counts(counts)
        self.filter_bar.blockSignals(False)
        self.subtask_list.load_subtasks(subtasks)
        total = counts.get("all", len(subtasks))
        self.subtasks_label.setText(f"SUBTASKS  ({total})")

    def clear(self):
        self.task_id = None
        self.title_label.setText("Task")
        self.description_label.setText("")
        self.status_label.setText("")
        self.priority_label.setText("")
        self.due_label.setText("")
        self.progress_label.setText("")
        self.subtask_list.load_subtasks([])
        self.subtasks_label.setText("SUBTASKS")
        self.btn_toggle.setEnabled(False)
        self.btn_edit.setEnabled(False)
        self.btn_delete.setEnabled(False)

    def enable_actions(self, enabled: bool):
        self.btn_toggle.setEnabled(enabled)
        self.btn_edit.setEnabled(enabled)
        self.btn_delete.setEnabled(enabled)

    def focus_quick_add(self):
        self.subtask_quick_add.focus_input()

    def set_search_text(self, text: str):
        if self.search_input.text() == text:
            return
        self.search_input.blockSignals(True)
        self.search_input.setText(text)
        self.search_input.blockSignals(False)

    def _on_toggle(self):
        if self.task_id:
            self.toggle_requested.emit(self.task_id)

    def _on_edit(self):
        if self.task_id:
            self.edit_requested.emit(self.task_id)

    def _on_delete(self):
        if self.task_id:
            self.delete_requested.emit(self.task_id)
