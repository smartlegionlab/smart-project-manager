# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from datetime import datetime

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QVBoxLayout
)

from smart_project_manager.ui import theme


class TaskHeaderWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.task_id = None
        self.manager = None

        self.setObjectName("taskHeader")
        self.setStyleSheet(f"""
            QFrame#taskHeader {{
                background-color: {theme.SURFACE};
                border: none;
                border-radius: 6px;
            }}
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(6)

        top_line = QHBoxLayout()
        top_line.setSpacing(10)

        title_column = QVBoxLayout()
        title_column.setSpacing(2)

        self.title_label = QLabel("No task selected")
        self.title_label.setStyleSheet(
            f"QLabel {{ font-size: 15px; font-weight: bold; color: {theme.TEXT}; "
            f"background: transparent; }}"
        )
        self.title_label.setWordWrap(True)
        self.title_label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.title_label.setMinimumWidth(0)
        title_column.addWidget(self.title_label)

        self.description_label = QLabel("")
        self.description_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; color: {theme.TEXT_MUTED}; background: transparent; }}"
        )
        self.description_label.setWordWrap(True)
        self.description_label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.description_label.setMinimumWidth(0)
        title_column.addWidget(self.description_label)

        top_line.addLayout(title_column, 1)

        right_column = QVBoxLayout()
        right_column.setSpacing(6)
        right_column.setAlignment(Qt.AlignRight | Qt.AlignTop)

        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet(theme.badge_style("transparent"))
        right_column.addWidget(self.status_label, 0, Qt.AlignRight)

        buttons_line = QHBoxLayout()
        buttons_line.setSpacing(6)
        buttons_line.setAlignment(Qt.AlignRight)

        self.btn_toggle = self._make_button("Mark Complete", "add")
        self.btn_toggle.clicked.connect(self.on_toggle_clicked)
        buttons_line.addWidget(self.btn_toggle)

        self.btn_edit = self._make_button("Edit", "warning")
        self.btn_edit.clicked.connect(self.on_edit_clicked)
        buttons_line.addWidget(self.btn_edit)

        self.btn_delete = self._make_button("Delete", "danger")
        self.btn_delete.clicked.connect(self.on_delete_clicked)
        buttons_line.addWidget(self.btn_delete)

        right_column.addLayout(buttons_line)

        top_line.addLayout(right_column)
        layout.addLayout(top_line)

        meta_line = QHBoxLayout()
        meta_line.setSpacing(16)

        self.priority_label = QLabel("")
        self.priority_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; color: {theme.TEXT}; font-weight: bold; "
            f"background: transparent; }}"
        )
        meta_line.addWidget(self.priority_label)

        self.due_label = QLabel("")
        self.due_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; color: {theme.TEXT_MUTED}; background: transparent; }}"
        )
        meta_line.addWidget(self.due_label)

        self.progress_label = QLabel("")
        self.progress_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; color: {theme.ACCENT}; font-weight: bold; "
            f"background: transparent; }}"
        )
        meta_line.addWidget(self.progress_label)

        meta_line.addStretch()
        layout.addLayout(meta_line)

        self.callbacks = {'toggle': None, 'edit': None, 'delete': None}

        self.update_task(None, None)

    def _make_button(self, text, role):
        btn = QPushButton(text)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFlat(True)
        btn.setStyleSheet(theme.flat_button_style(role))
        return btn

    def set_callbacks(self, toggle_cb, edit_cb, delete_cb):
        self.callbacks['toggle'] = toggle_cb
        self.callbacks['edit'] = edit_cb
        self.callbacks['delete'] = delete_cb

    def update_task(self, task, manager):
        self.task_id = task.id if task else None
        self.manager = manager

        if not task:
            self.title_label.setText("No task selected")
            self.title_label.setStyleSheet(
                f"QLabel {{ font-size: 15px; font-weight: bold; color: {theme.TEXT_FAINT}; "
                f"background: transparent; }}"
            )
            self.description_label.setText("Pick a task from the list on the left.")
            self.priority_label.setText("")
            self.due_label.setText("")
            self.progress_label.setText("")
            self.status_label.setText("")
            self.status_label.setStyleSheet(theme.badge_style("transparent"))
            self.btn_toggle.setText("Mark Complete")
            self.btn_toggle.setEnabled(False)
            self.btn_edit.setEnabled(False)
            self.btn_delete.setEnabled(False)
            return

        self.btn_toggle.setEnabled(True)
        self.btn_edit.setEnabled(True)
        self.btn_delete.setEnabled(True)

        self.title_label.setText(task.title)
        self.title_label.setStyleSheet(
            f"QLabel {{ font-size: 15px; font-weight: bold; color: {theme.TEXT}; "
            f"background: transparent; }}"
        )
        self.description_label.setText(task.description or "")

        priority_text = theme.PRIORITY_LABELS.get(task.priority, "")
        priority_color = theme.PRIORITY_COLORS.get(task.priority, theme.TEXT_MUTED)
        self.priority_label.setText(f"Priority: {priority_text}")
        self.priority_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; color: {priority_color}; font-weight: bold; "
            f"background: transparent; }}"
        )

        if task.due_date:
            try:
                due_date = datetime.fromisoformat(task.due_date).date()
                if not task.completed and due_date < datetime.now().date():
                    self.due_label.setText(f"Due: {task.due_date} (overdue)")
                    due_color = theme.DANGER
                else:
                    self.due_label.setText(f"Due: {task.due_date}")
                    due_color = theme.TEXT_MUTED
            except ValueError:
                self.due_label.setText(f"Due: {task.due_date}")
                due_color = theme.TEXT_MUTED
        else:
            self.due_label.setText("No due date")
            due_color = theme.TEXT_FAINT
        self.due_label.setStyleSheet(
            f"QLabel {{ font-size: 11px; color: {due_color}; font-weight: bold; "
            f"background: transparent; }}"
        )

        subtasks = manager.get_subtasks_by_task(task.id) if manager else []
        if subtasks:
            completed = sum(1 for subtask in subtasks if subtask.completed)
            progress = manager.get_task_progress(task.id)
            self.progress_label.setText(
                f"Progress: {completed}/{len(subtasks)} ({progress:.0f}%)"
            )
        else:
            progress = manager.get_task_progress(task.id) if manager else 0
            self.progress_label.setText(f"Progress: {progress:.0f}%")

        if task.completed:
            self.status_label.setText("Completed")
            self.status_label.setStyleSheet(theme.badge_style(theme.PROJECT_STATUS_COLORS["Completed"]))
            self.btn_toggle.setText("Mark Pending")
        else:
            self.status_label.setText("Pending")
            self.status_label.setStyleSheet(theme.badge_style("#b07a1e"))
            self.btn_toggle.setText("Mark Complete")

    def on_toggle_clicked(self):
        if self.callbacks['toggle'] and self.task_id:
            self.callbacks['toggle'](self.task_id)

    def on_edit_clicked(self):
        if self.callbacks['edit'] and self.task_id:
            self.callbacks['edit'](self.task_id)

    def on_delete_clicked(self):
        if self.callbacks['delete'] and self.task_id:
            self.callbacks['delete'](self.task_id)
