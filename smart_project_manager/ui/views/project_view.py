# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QLineEdit, QMenu, QPushButton, QSplitter,
    QToolButton, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme
from smart_project_manager.ui.widgets.filter_chip_bar import FilterChipBar
from smart_project_manager.ui.widgets.panel_header import PanelHeader
from smart_project_manager.ui.widgets.project_progress_widget import ProjectProgressWidget
from smart_project_manager.ui.widgets.quick_add_bar import QuickAddBar
from smart_project_manager.ui.widgets.task_list_widget import TaskListWidget
from smart_project_manager.ui.views.task_inspector import TaskInspector


class ProjectView(QWidget):
    task_selected = pyqtSignal(str)
    task_toggled = pyqtSignal(str)
    task_activated = pyqtSignal(str)
    task_edit_requested = pyqtSignal(str)
    task_delete_requested = pyqtSignal(str)
    new_task_requested = pyqtSignal()
    quick_add_task_requested = pyqtSignal(str)
    task_search_changed = pyqtSignal(str)
    task_filter_changed = pyqtSignal(str)
    clear_completed_requested = pyqtSignal()

    project_edit_requested = pyqtSignal()
    project_delete_requested = pyqtSignal()

    inspector_close_requested = pyqtSignal()
    subtask_toggled = pyqtSignal(str)
    subtask_activated = pyqtSignal(str)
    subtask_edit_requested = pyqtSignal(str)
    subtask_delete_requested = pyqtSignal(str)
    subtask_quick_add_requested = pyqtSignal(str)
    subtask_filter_changed = pyqtSignal(str)
    subtask_search_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.project_id = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 12, 20, 16)
        layout.setSpacing(8)

        self.project_header = PanelHeader("PROJECT")
        layout.addWidget(self.project_header)

        self.project_summary = ProjectProgressWidget(self)
        self.project_summary.btn_edit_project.clicked.connect(self.project_edit_requested)
        self.project_summary.btn_delete_project.clicked.connect(self.project_delete_requested)
        layout.addWidget(self.project_summary)

        self.content_splitter = QSplitter(Qt.Horizontal)
        self.content_splitter.setChildrenCollapsible(False)
        self.content_splitter.setHandleWidth(8)

        tasks_panel = QWidget()
        tasks_layout = QVBoxLayout(tasks_panel)
        tasks_layout.setContentsMargins(0, 0, 0, 0)
        tasks_layout.setSpacing(6)

        tasks_header = QHBoxLayout()
        tasks_header.setSpacing(6)
        self.tasks_label = QLabel("TASKS")
        self.tasks_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 10px; font-weight: bold; "
            f"background: transparent; }}"
        )
        tasks_header.addWidget(self.tasks_label)
        tasks_header.addStretch()

        self.btn_menu = QToolButton()
        self.btn_menu.setText("...")
        self.btn_menu.setCursor(Qt.PointingHandCursor)
        self.btn_menu.setFixedSize(26, 24)
        self.btn_menu.setStyleSheet(theme.menu_button_style())
        self.btn_menu.setPopupMode(QToolButton.InstantPopup)
        self.tasks_menu = QMenu(self.btn_menu)
        self.btn_menu.setMenu(self.tasks_menu)
        tasks_header.addWidget(self.btn_menu)

        self.btn_add_task = QPushButton("+ Add")
        self.btn_add_task.setCursor(Qt.PointingHandCursor)
        self.btn_add_task.setFlat(True)
        self.btn_add_task.setStyleSheet(theme.flat_button_style("add"))
        self.btn_add_task.clicked.connect(self.new_task_requested)
        tasks_header.addWidget(self.btn_add_task)

        tasks_layout.addLayout(tasks_header)

        self.filter_bar = FilterChipBar(
            [("all", "All"), ("active", "Active"), ("done", "Done"), ("overdue", "Overdue")],
            "all"
        )
        self.filter_bar.filter_changed.connect(self.task_filter_changed)
        tasks_layout.addWidget(self.filter_bar)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search tasks...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.task_search_changed)
        tasks_layout.addWidget(self.search_input)

        self.task_list = TaskListWidget(self)
        self.task_list.task_selected.connect(self.task_selected)
        self.task_list.task_toggled.connect(self.task_toggled)
        self.task_list.task_activated.connect(self.task_activated)
        self.task_list.task_edit_requested.connect(self.task_edit_requested)
        self.task_list.task_delete_requested.connect(self.task_delete_requested)
        self.task_list.setContextMenuPolicy(Qt.CustomContextMenu)
        tasks_layout.addWidget(self.task_list, 1)

        self.quick_add = QuickAddBar("Add task and press Enter")
        self.quick_add.submitted.connect(self.quick_add_task_requested)
        self.quick_add.set_enabled_state(False)
        tasks_layout.addWidget(self.quick_add)

        self.content_splitter.addWidget(tasks_panel)

        self.inspector = TaskInspector(self)
        self.inspector.close_requested.connect(self.inspector_close_requested)
        self.inspector.toggle_requested.connect(self.task_toggled)
        self.inspector.edit_requested.connect(self.task_edit_requested)
        self.inspector.delete_requested.connect(self.task_delete_requested)
        self.inspector.subtask_toggled.connect(self.subtask_toggled)
        self.inspector.subtask_activated.connect(self.subtask_activated)
        self.inspector.subtask_edit_requested.connect(self.subtask_edit_requested)
        self.inspector.subtask_delete_requested.connect(self.subtask_delete_requested)
        self.inspector.subtask_quick_add_requested.connect(self.subtask_quick_add_requested)
        self.inspector.subtask_filter_changed.connect(self.subtask_filter_changed)
        self.inspector.subtask_search_changed.connect(self.subtask_search_changed)
        self.inspector.setVisible(False)
        self.content_splitter.addWidget(self.inspector)

        self.content_splitter.setStretchFactor(0, 1)
        self.content_splitter.setStretchFactor(1, 0)
        self.content_splitter.setSizes([760, 360])

        layout.addWidget(self.content_splitter, 1)

        self._build_menu()

    def _build_menu(self):
        self.tasks_menu.aboutToShow.connect(self._refresh_menu)
        self._refresh_menu()

    def _refresh_menu(self):
        self.tasks_menu.clear()
        clear_action = self.tasks_menu.addAction(
            self._clear_completed_text
        )
        clear_action.setEnabled(self._clear_completed_enabled)
        clear_action.triggered.connect(lambda: self.clear_completed_requested.emit())
        self.tasks_menu.addSeparator()
        new_action = self.tasks_menu.addAction("New Task...")
        new_action.triggered.connect(lambda: self.new_task_requested.emit())

    _clear_completed_text = "Clear Completed (0)"
    _clear_completed_enabled = False

    def set_clear_completed(self, count: int):
        self._clear_completed_text = f"Clear Completed ({count})"
        self._clear_completed_enabled = count > 0

    def set_project(self, project, manager):
        self.project_id = project.id if project else None
        self.project_summary.update_progress(project, manager)
        self.quick_add.set_enabled_state(project is not None)
        self.btn_add_task.setEnabled(project is not None)

    def set_tasks(self, tasks, total_count: int, filter_key: str, counts: dict):
        self.tasks_label.setText(f"TASKS  ({total_count})")
        self.filter_bar.blockSignals(True)
        self.filter_bar.set_current(filter_key)
        self.filter_bar.set_counts(counts)
        self.filter_bar.blockSignals(False)
        self.task_list.load_tasks(tasks)

    def set_filter_key(self, key: str):
        self.filter_bar.blockSignals(True)
        self.filter_bar.set_current(key)
        self.filter_bar.blockSignals(False)

    def set_search_text(self, text: str):
        if self.search_input.text() == text:
            return
        self.search_input.blockSignals(True)
        self.search_input.setText(text)
        self.search_input.blockSignals(False)

    def set_current_task(self, task_id: str):
        self.task_list.set_current_id(task_id)

    def open_inspector(self, task, manager, subtasks, filter_key: str, counts: dict):
        self.inspector.set_task(task, manager, subtasks, filter_key, counts)
        if not self.inspector.isVisible():
            self.inspector.setVisible(True)
            total = max(self.content_splitter.width(), 900)
            self.content_splitter.setSizes([max(480, total - 380), 380])
        self.set_current_task(task.id)

    def update_inspector(self, task, manager, subtasks, filter_key: str, counts: dict):
        if not self.inspector.isVisible():
            return
        self.inspector.set_task(task, manager, subtasks, filter_key, counts)
        if task:
            self.set_current_task(task.id)

    def close_inspector(self):
        self.inspector.setVisible(False)
        self.inspector.clear()

    def is_inspector_open(self) -> bool:
        return self.inspector.isVisible()

    def inspector_task_id(self):
        return self.inspector.task_id

    def focus_quick_add(self):
        self.quick_add.focus_input()

    def focus_task_list(self):
        self.task_list.setFocus()
