# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtWidgets import (
    QWidget, QLabel, QHBoxLayout, QProgressBar
)

from smart_project_manager.ui import theme


class StatisticsWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 2, 14, 2)
        layout.setSpacing(22)

        self.projects_label = self._make_stat(layout, "Projects", theme.ACCENT, "0")
        self.tasks_label = self._make_stat(layout, "Tasks", theme.SUCCESS, "0/0")
        self.subtasks_label = self._make_stat(layout, "Subtasks", "#b07ce8", "0/0")
        self.ideas_label = self._make_stat(layout, "Ideas", theme.WARNING, "0")

        layout.addStretch()

        self.tasks_progress_text, self.tasks_progress_bar = self._make_progress(
            layout, theme.SUCCESS
        )
        self.subtasks_progress_text, self.subtasks_progress_bar = self._make_progress(
            layout, "#b07ce8"
        )

    def _make_stat(self, parent_layout, title, color, initial_value):
        container = QWidget()
        box = QHBoxLayout(container)
        box.setContentsMargins(0, 0, 0, 0)
        box.setSpacing(5)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            f"QLabel {{ color: {color}; font-size: 11px; font-weight: bold; "
            f"background: transparent; }}"
        )
        box.addWidget(title_label)

        value_label = QLabel(initial_value)
        value_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 13px; font-weight: bold; "
            f"background: transparent; }}"
        )
        box.addWidget(value_label)

        parent_layout.addWidget(container)
        return value_label

    def _make_progress(self, parent_layout, color):
        text_label = QLabel("0%")
        text_label.setStyleSheet(
            f"QLabel {{ color: {color}; font-size: 11px; font-weight: bold; "
            f"background: transparent; }}"
        )
        parent_layout.addWidget(text_label)

        bar = QProgressBar()
        bar.setTextVisible(False)
        bar.setFixedSize(110, 9)
        bar.setStyleSheet(theme.progress_bar_style(color))
        bar.setValue(0)
        parent_layout.addWidget(bar)
        return text_label, bar

    def update_stats(self, stats):
        self.projects_label.setText(str(stats['projects']))
        self.tasks_label.setText(f"{stats['completed_tasks']}/{stats['tasks']}")
        self.subtasks_label.setText(f"{stats['completed_subtasks']}/{stats['subtasks']}")
        self.ideas_label.setText(str(stats.get('ideas', 0)))

        tasks_pct = stats['task_completion_rate']
        self.tasks_progress_bar.setValue(int(tasks_pct))
        self.tasks_progress_text.setText(f"{tasks_pct:.0f}%")

        subtasks_pct = stats['subtask_completion_rate']
        self.subtasks_progress_bar.setValue(int(subtasks_pct))
        self.subtasks_progress_text.setText(f"{subtasks_pct:.0f}%")
