# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from datetime import datetime

from PyQt5.QtCore import QSize, Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QListView, QListWidget, QListWidgetItem,
    QProgressBar, QPushButton, QSizePolicy, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme


class OverviewView(QWidget):
    project_requested = pyqtSignal(str)
    new_project_requested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.manager = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 16)
        layout.setSpacing(12)

        header = QHBoxLayout()
        header.setSpacing(12)

        title_column = QVBoxLayout()
        title_column.setSpacing(2)
        title = QLabel("Overview")
        title.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 22px; font-weight: bold; "
            f"background: transparent; }}"
        )
        title_column.addWidget(title)
        subtitle = QLabel("A clear starting point for every project.")
        subtitle.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 12px; "
            f"background: transparent; }}"
        )
        title_column.addWidget(subtitle)
        header.addLayout(title_column, 1)

        self.btn_new_project = QPushButton("+ Add Project")
        self.btn_new_project.setCursor(Qt.PointingHandCursor)
        self.btn_new_project.setFlat(True)
        self.btn_new_project.setStyleSheet(theme.flat_button_style("add"))
        self.btn_new_project.clicked.connect(self.new_project_requested)
        header.addWidget(self.btn_new_project, 0, Qt.AlignTop)

        layout.addLayout(header)

        tiles = QHBoxLayout()
        tiles.setSpacing(8)
        self.projects_value = self._make_tile(tiles, "Projects", theme.ACCENT)
        self.tasks_value = self._make_tile(tiles, "Active tasks", theme.SUCCESS)
        self.overdue_value = self._make_tile(tiles, "Overdue", theme.DANGER)
        self.ideas_value = self._make_tile(tiles, "Ideas", theme.WARNING)
        layout.addLayout(tiles)

        self.project_list = QListWidget()
        self.project_list.setStyleSheet(f"""
            QListWidget {{
                background: transparent;
                border: none;
                outline: 0;
                padding: 0px;
            }}
            QListWidget::item {{
                background: transparent;
                border: 1px solid transparent;
                border-radius: 6px;
                padding: 0px;
                margin: 2px 0px;
            }}
            QListWidget::item:hover {{
                background-color: {theme.SURFACE_HOVER};
                border: 1px solid {theme.BORDER};
            }}
            QListWidget::item:selected {{
                background-color: {theme.ACCENT_SOFT};
                border: 1px solid {theme.ACCENT_BORDER};
            }}
        """)
        self.project_list.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.project_list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.project_list.setResizeMode(QListView.Adjust)
        self.project_list.setSpacing(2)
        self.project_list.itemClicked.connect(self._on_item_activated)
        self.project_list.itemDoubleClicked.connect(self._on_item_activated)
        self.project_list.itemActivated.connect(self._on_item_activated)
        layout.addWidget(self.project_list, 1)

    def _make_tile(self, parent_layout, title: str, accent: str) -> QLabel:
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {theme.SURFACE};
                border: none;
                border-radius: 6px;
            }}
        """)
        frame.setMinimumHeight(58)

        box = QVBoxLayout(frame)
        box.setContentsMargins(12, 8, 12, 8)
        box.setSpacing(2)

        title_label = QLabel(title.upper())
        title_label.setStyleSheet(
            f"QLabel {{ color: {accent}; font-size: 9px; font-weight: bold; "
            f"background: transparent; }}"
        )
        box.addWidget(title_label)

        value_label = QLabel("0")
        value_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 18px; font-weight: bold; "
            f"background: transparent; }}"
        )
        box.addWidget(value_label)

        parent_layout.addWidget(frame, 1)
        return value_label

    def set_data(self, manager):
        self.manager = manager
        projects = manager.get_all_projects()
        ideas = manager.get_all_ideas()

        total_tasks = len(manager.tasks)
        active_tasks = sum(1 for task in manager.tasks.values() if not task.completed)
        today = datetime.now().date()
        overdue = 0
        for task in manager.tasks.values():
            if task.completed or not task.due_date:
                continue
            try:
                if datetime.fromisoformat(task.due_date).date() < today:
                    overdue += 1
            except ValueError:
                pass

        self.projects_value.setText(str(len(projects)))
        self.tasks_value.setText(str(active_tasks))
        self.overdue_value.setText(str(overdue))
        self.ideas_value.setText(str(len(ideas)))

        self.project_list.clear()
        if not projects:
            self._add_empty_state()
            return

        sorted_projects = sorted(
            projects, key=lambda project: project.updated_at or "", reverse=True
        )
        for project in sorted_projects:
            self._add_project_card(project, manager)

    def _add_empty_state(self):
        item = QListWidgetItem()
        item.setFlags(Qt.NoItemFlags)
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 40, 20, 40)
        layout.setSpacing(10)

        label = QLabel("No projects yet")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 18px; font-weight: bold; "
            f"background: transparent; }}"
        )
        layout.addWidget(label)

        hint = QLabel("Create your first project to start organizing tasks and subtasks.")
        hint.setAlignment(Qt.AlignCenter)
        hint.setWordWrap(True)
        hint.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 12px; "
            f"background: transparent; }}"
        )
        layout.addWidget(hint)

        button = QPushButton("+ Add Project")
        button.setCursor(Qt.PointingHandCursor)
        button.setFlat(True)
        button.setStyleSheet(theme.flat_button_style("add"))
        button.clicked.connect(self.new_project_requested)
        layout.addWidget(button, 0, Qt.AlignHCenter)

        item.setSizeHint(widget.sizeHint())
        self.project_list.addItem(item)
        self.project_list.setItemWidget(item, widget)

    def _add_project_card(self, project, manager):
        tasks = manager.get_tasks_by_project(project.id)
        total_tasks = len(tasks)
        completed_tasks = sum(1 for task in tasks if task.completed)
        active_tasks = total_tasks - completed_tasks

        total_subtasks = 0
        completed_subtasks = 0
        overdue = 0
        today = datetime.now().date()
        for task in tasks:
            subtasks = manager.get_subtasks_by_task(task.id)
            total_subtasks += len(subtasks)
            completed_subtasks += sum(1 for subtask in subtasks if subtask.completed)
            if task.completed or not task.due_date:
                continue
            try:
                if datetime.fromisoformat(task.due_date).date() < today:
                    overdue += 1
            except ValueError:
                pass

        progress = manager.get_project_progress(project.id)

        widget = QWidget()
        widget.setObjectName("overviewCard")
        widget.setCursor(Qt.PointingHandCursor)
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(14, 10, 10, 10)
        layout.setSpacing(12)

        text_column = QVBoxLayout()
        text_column.setSpacing(4)

        name_label = QLabel(project.name)
        name_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 14px; font-weight: bold; "
            f"background: transparent; }}"
        )
        name_label.setWordWrap(True)
        name_label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        text_column.addWidget(name_label)

        if project.description:
            description = project.description
            if len(description) > 120:
                description = description[:117] + "..."
            desc_label = QLabel(description)
            desc_label.setStyleSheet(
                f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 11px; "
                f"background: transparent; }}"
            )
            desc_label.setWordWrap(True)
            text_column.addWidget(desc_label)

        meta_parts = [f"{active_tasks} active", f"{completed_tasks}/{total_tasks} tasks"]
        if total_subtasks:
            meta_parts.append(f"{completed_subtasks}/{total_subtasks} subtasks")
        if project.updated_at:
            try:
                updated = datetime.fromisoformat(project.updated_at).strftime("%d %b %Y")
                meta_parts.append(f"updated {updated}")
            except ValueError:
                pass
        meta_label = QLabel("   |   ".join(meta_parts))
        meta_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 10px; "
            f"background: transparent; }}"
        )
        text_column.addWidget(meta_label)
        layout.addLayout(text_column, 1)

        side_column = QVBoxLayout()
        side_column.setSpacing(4)
        side_column.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        if overdue:
            overdue_label = QLabel(f"Overdue {overdue}")
            overdue_label.setStyleSheet(theme.badge_style(theme.DANGER))
            overdue_label.setAlignment(Qt.AlignCenter)
            side_column.addWidget(overdue_label, 0, Qt.AlignRight)

        progress_row = QHBoxLayout()
        progress_row.setSpacing(6)
        bar = QProgressBar()
        bar.setTextVisible(False)
        bar.setFixedSize(110, 6)
        bar.setRange(0, 100)
        bar.setValue(int(round(progress)))
        bar.setStyleSheet(
            theme.progress_bar_style(
                theme.SUCCESS,
                background=theme.SURFACE_RAISED,
                border=theme.BORDER_STRONG
            )
        )
        progress_row.addWidget(bar)

        percent = QLabel(f"{progress:.0f}%")
        percent.setStyleSheet(
            f"QLabel {{ color: {theme.SUCCESS}; font-size: 11px; font-weight: bold; "
            f"background: transparent; }}"
        )
        progress_row.addWidget(percent)
        side_column.addLayout(progress_row)

        open_button = QPushButton("Open")
        open_button.setCursor(Qt.PointingHandCursor)
        open_button.setFlat(True)
        open_button.setStyleSheet(theme.flat_button_style("neutral"))
        open_button.clicked.connect(
            lambda checked=False, pid=project.id: self.project_requested.emit(pid)
        )
        side_column.addWidget(open_button, 0, Qt.AlignRight)

        layout.addLayout(side_column)

        item = QListWidgetItem()
        item.setData(Qt.UserRole, project.id)
        item.setSizeHint(QSize(0, widget.sizeHint().height()))
        self.project_list.addItem(item)
        self.project_list.setItemWidget(item, widget)

    def _on_item_activated(self, item):
        project_id = item.data(Qt.UserRole)
        if project_id:
            self.project_requested.emit(project_id)
