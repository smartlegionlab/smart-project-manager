# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from PyQt5.QtWidgets import (
    QWidget, QPushButton, QVBoxLayout, QMessageBox, QDialog,
    QHBoxLayout, QMenu, QAction, QDesktopWidget, QStatusBar, QFileDialog,
    QMainWindow, QSplitter, QLineEdit
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt

from smart_project_manager.core.managers.project_manager import ProjectManager
from smart_project_manager.ui.dialogs.project_dialog import ProjectDialog
from smart_project_manager.ui.dialogs.task_dialog import TaskDialog
from smart_project_manager.ui.dialogs.subtask_dialog import SubTaskDialog
from smart_project_manager.ui.dialogs.idea_dialog import IdeaDialog
from smart_project_manager.ui.widgets.project_progress_widget import ProjectProgressWidget
from smart_project_manager.ui.widgets.project_list_widget import ProjectListWidget
from smart_project_manager.ui.widgets.idea_list_widget import IdeaListWidget
from smart_project_manager.ui.widgets.task_list_widget import TaskListWidget
from smart_project_manager.ui.widgets.subtask_list_widget import SubtaskListWidget
from smart_project_manager.ui.widgets.statistic_widget import StatisticsWidget
from smart_project_manager.ui.widgets.task_header_widget import TaskHeaderWidget
from smart_project_manager.ui.widgets.panel_header import PanelHeader


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.manager = ProjectManager()
        self.current_project_id: Optional[str] = None
        self.current_task_id: Optional[str] = None
        self.current_idea_id: Optional[str] = None

        self._updating = False
        self._project_search_text = ""
        self._task_search_text = ""
        self._subtask_search_text = ""
        self._idea_search_text = ""

        self.setWindowTitle('Smart Project Manager')
        self.setMinimumSize(800, 600)
        self.resize(1300, 800)

        self.setup_application_icon()

        self.setStyleSheet("""
            QMainWindow {
                background-color: #14171b;
            }
            QWidget {
                color: #ffffff;
                font-family: Arial;
            }
            QSplitter::handle {
                background-color: #14171b;
            }
            QSplitter::handle:horizontal {
                width: 8px;
            }
            QSplitter::handle:vertical {
                height: 8px;
            }
        """)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.setup_menu_bar()
        self.setup_ui()
        self.setup_status_bar()

        self._reload_preserving_selection()

        self.center_window()

    def setup_application_icon(self):
        project_root = Path(__file__).parent.parent
        icon_path = project_root / "data" / "icons" / "icon.png"
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))

    def create_desktop_entry(self):
        from smart_project_manager.ui.dialogs.desktop_entry_dialog import DesktopEntryDialog
        dialog = DesktopEntryDialog(self)
        dialog.exec_()

    def center_window(self):
        frame = self.frameGeometry()
        center_point = QDesktopWidget().availableGeometry().center()
        frame.moveCenter(center_point)
        self.move(frame.topLeft())

    def setup_menu_bar(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu('File')

        if sys.platform.startswith('linux'):
            desktop_entry_action = QAction('Create Desktop Entry...', self)
            desktop_entry_action.triggered.connect(self.create_desktop_entry)
            file_menu.addAction(desktop_entry_action)
            file_menu.addSeparator()

        new_project_action = QAction('New Project', self)
        new_project_action.setShortcut('Ctrl+N')
        new_project_action.triggered.connect(self.create_project)
        file_menu.addAction(new_project_action)

        new_task_action = QAction('New Task', self)
        new_task_action.setShortcut('Ctrl+T')
        new_task_action.triggered.connect(self.create_task_in_current_project)
        file_menu.addAction(new_task_action)

        new_subtask_action = QAction('New Subtask', self)
        new_subtask_action.setShortcut('Ctrl+Shift+T')
        new_subtask_action.triggered.connect(self.create_subtask_in_current_task)
        file_menu.addAction(new_subtask_action)

        new_idea_action = QAction('New Idea', self)
        new_idea_action.setShortcut('Ctrl+Shift+I')
        new_idea_action.triggered.connect(self.create_idea)
        file_menu.addAction(new_idea_action)

        file_menu.addSeparator()

        import_action = QAction('Import...', self)
        import_action.setShortcut('Ctrl+I')
        import_action.triggered.connect(self.import_data)
        file_menu.addAction(import_action)

        export_action = QAction('Export...', self)
        export_action.setShortcut('Ctrl+Shift+S')
        export_action.triggered.connect(self.export_data)
        file_menu.addAction(export_action)

        export_md_action = QAction('Export Project to Markdown...', self)
        export_md_action.setShortcut('Ctrl+Shift+M')
        export_md_action.triggered.connect(self.export_project_to_markdown)
        file_menu.addAction(export_md_action)

        file_menu.addSeparator()

        exit_action = QAction('Exit', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        edit_menu = menubar.addMenu('Edit')

        edit_project_action = QAction('Edit Project', self)
        edit_project_action.setShortcut('Ctrl+E')
        edit_project_action.triggered.connect(self.edit_current_project)
        edit_menu.addAction(edit_project_action)

        delete_project_action = QAction('Delete Project', self)
        delete_project_action.setShortcut('Ctrl+D')
        delete_project_action.triggered.connect(self.delete_current_project)
        edit_menu.addAction(delete_project_action)

        edit_menu.addSeparator()

        edit_task_action = QAction('Edit Task', self)
        edit_task_action.setShortcut('Ctrl+Shift+E')
        edit_task_action.triggered.connect(self.edit_current_task)
        edit_menu.addAction(edit_task_action)

        delete_task_action = QAction('Delete Task', self)
        delete_task_action.setShortcut('Ctrl+Shift+D')
        delete_task_action.triggered.connect(self.delete_current_task)
        edit_menu.addAction(delete_task_action)

        edit_menu.addSeparator()

        edit_idea_action = QAction('Edit Idea', self)
        edit_idea_action.setShortcut('Ctrl+Alt+E')
        edit_idea_action.triggered.connect(self.edit_current_idea)
        edit_menu.addAction(edit_idea_action)

        delete_idea_action = QAction('Delete Idea', self)
        delete_idea_action.setShortcut('Ctrl+Alt+R')
        delete_idea_action.triggered.connect(self.delete_current_idea)
        edit_menu.addAction(delete_idea_action)

        view_menu = menubar.addMenu('View')

        refresh_action = QAction('Refresh', self)
        refresh_action.setShortcut('F5')
        refresh_action.triggered.connect(self.refresh_view)
        view_menu.addAction(refresh_action)

        help_menu = menubar.addMenu('Help')

        help_action = QAction('Help', self)
        help_action.setShortcut('F1')
        help_action.triggered.connect(self.show_help)
        help_menu.addAction(help_action)

        shortcuts_action = QAction('Keyboard Shortcuts', self)
        shortcuts_action.setShortcut('Ctrl+/')
        shortcuts_action.triggered.connect(self.show_shortcuts)
        help_menu.addAction(shortcuts_action)

        help_menu.addSeparator()

        about_action = QAction('About', self)
        about_action.setShortcut('Ctrl+A')
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def setup_ui(self):
        main_layout = QHBoxLayout(self.central_widget)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(0)

        self.main_splitter = QSplitter(Qt.Horizontal)
        self.main_splitter.setChildrenCollapsible(False)
        self.main_splitter.setHandleWidth(8)

        left_panel = self._build_left_panel()
        self.main_splitter.addWidget(left_panel)

        right_panel = self._build_right_panel()
        self.main_splitter.addWidget(right_panel)

        self.main_splitter.setStretchFactor(0, 0)
        self.main_splitter.setStretchFactor(1, 1)
        self.main_splitter.setSizes([320, 980])

        main_layout.addWidget(self.main_splitter)

    def _build_left_panel(self):
        panel = QWidget()
        panel.setMinimumWidth(240)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.left_splitter = QSplitter(Qt.Vertical)
        self.left_splitter.setChildrenCollapsible(False)
        self.left_splitter.setHandleWidth(8)

        self.left_splitter.addWidget(self._build_projects_section())
        self.left_splitter.addWidget(self._build_ideas_section())

        self.left_splitter.setStretchFactor(0, 3)
        self.left_splitter.setStretchFactor(1, 1)
        self.left_splitter.setSizes([520, 280])

        layout.addWidget(self.left_splitter)

        return panel

    def _build_projects_section(self):
        section = QWidget()
        layout = QVBoxLayout(section)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        self.projects_header = PanelHeader("PROJECTS")
        layout.addWidget(self.projects_header)

        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(4)

        self.btn_new_project = self._make_flat_button("+ New", "#2a8f5e", "#34a56e")
        self.btn_new_project.clicked.connect(self.create_project)
        buttons_layout.addWidget(self.btn_new_project)

        buttons_layout.addStretch()

        layout.addLayout(buttons_layout)

        self.project_search_input = QLineEdit(self)
        self.project_search_input.setPlaceholderText("Search projects...")
        self.project_search_input.setClearButtonEnabled(True)
        self.project_search_input.textChanged.connect(self.on_project_search_changed)
        self.project_search_input.setStyleSheet("""
            QLineEdit {
                background-color: #1c1f24;
                border: 1px solid #2f343d;
                border-radius: 4px;
                padding: 5px 10px;
                font-size: 12px;
                color: #ffffff;
            }
            QLineEdit:focus {
                border: 1px solid #2a6fb0;
            }
        """)
        layout.addWidget(self.project_search_input)

        self.project_list = ProjectListWidget(self)
        self.project_list.project_selected.connect(self.on_project_selected)
        self.project_list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.project_list.customContextMenuRequested.connect(self.show_project_context_menu)
        layout.addWidget(self.project_list, 1)

        return section

    def _build_ideas_section(self):
        section = QWidget()
        layout = QVBoxLayout(section)
        layout.setContentsMargins(0, 8, 0, 0)
        layout.setSpacing(8)

        ideas_header_row = QHBoxLayout()
        ideas_header_row.setSpacing(6)

        self.ideas_header = PanelHeader("IDEAS")
        ideas_header_row.addWidget(self.ideas_header, 1)

        self.btn_new_idea = self._make_flat_button("+ Add", "#2a8f5e", "#34a56e")
        self.btn_new_idea.clicked.connect(self.create_idea)
        ideas_header_row.addWidget(self.btn_new_idea)

        layout.addLayout(ideas_header_row)

        self.idea_search_input = QLineEdit(self)
        self.idea_search_input.setPlaceholderText("Search ideas...")
        self.idea_search_input.setClearButtonEnabled(True)
        self.idea_search_input.textChanged.connect(self.on_idea_search_changed)
        self.idea_search_input.setStyleSheet("""
            QLineEdit {
                background-color: #1c1f24;
                border: 1px solid #2f343d;
                border-radius: 4px;
                padding: 5px 10px;
                font-size: 12px;
                color: #ffffff;
            }
            QLineEdit:focus {
                border: 1px solid #2a6fb0;
            }
        """)
        layout.addWidget(self.idea_search_input)

        self.idea_list = IdeaListWidget(self)
        self.idea_list.idea_selected.connect(self.on_idea_selected)
        self.idea_list.idea_activated.connect(self.edit_idea_by_id)
        self.idea_list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.idea_list.customContextMenuRequested.connect(self.show_idea_context_menu)
        layout.addWidget(self.idea_list, 1)

        return section

    def _build_right_panel(self):
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(8, 0, 0, 0)
        layout.setSpacing(8)

        self.project_header = PanelHeader("PROJECT")
        layout.addWidget(self.project_header)

        self.project_progress_widget = ProjectProgressWidget(self)
        self.project_progress_widget.btn_edit_project.clicked.connect(self.edit_current_project)
        self.project_progress_widget.btn_delete_project.clicked.connect(self.delete_current_project)
        self.project_progress_widget.show_empty()

        self.right_splitter = QSplitter(Qt.Vertical)
        self.right_splitter.setChildrenCollapsible(False)
        self.right_splitter.setHandleWidth(8)

        project_section = QWidget()
        project_section_layout = QVBoxLayout(project_section)
        project_section_layout.setContentsMargins(0, 0, 0, 0)
        project_section_layout.setSpacing(0)
        project_section_layout.addWidget(self.project_progress_widget)

        self.right_splitter.addWidget(project_section)

        bottom_splitter = QSplitter(Qt.Horizontal)
        bottom_splitter.setChildrenCollapsible(False)
        bottom_splitter.setHandleWidth(8)

        tasks_panel = QWidget()
        tasks_layout = QVBoxLayout(tasks_panel)
        tasks_layout.setContentsMargins(0, 0, 0, 0)
        tasks_layout.setSpacing(8)

        tasks_header_row = QHBoxLayout()
        tasks_header_row.setSpacing(6)
        self.tasks_header = PanelHeader("TASKS")
        tasks_header_row.addWidget(self.tasks_header, 1)

        self.btn_clear_completed = self._make_flat_button(
            "Clear Completed (0)", "#3a3f48", "#4a505b"
        )
        self.btn_clear_completed.clicked.connect(self.clear_completed_tasks_in_current_project)
        self.btn_clear_completed.setEnabled(False)
        tasks_header_row.addWidget(self.btn_clear_completed)

        self.btn_new_task = self._make_flat_button("+ Add", "#2a8f5e", "#34a56e")
        self.btn_new_task.clicked.connect(self.create_task_in_current_project)
        tasks_header_row.addWidget(self.btn_new_task)

        tasks_layout.addLayout(tasks_header_row)

        self.task_search_input = QLineEdit(self)
        self.task_search_input.setPlaceholderText("Search tasks...")
        self.task_search_input.setClearButtonEnabled(True)
        self.task_search_input.textChanged.connect(self.on_task_search_changed)
        self.task_search_input.setStyleSheet("""
            QLineEdit {
                background-color: #1c1f24;
                border: 1px solid #2f343d;
                border-radius: 4px;
                padding: 5px 10px;
                font-size: 12px;
                color: #ffffff;
            }
            QLineEdit:focus {
                border: 1px solid #2a6fb0;
            }
        """)
        tasks_layout.addWidget(self.task_search_input)

        self.task_list = TaskListWidget(self)
        self.task_list.manager = self.manager
        self.task_list.task_selected.connect(self.on_task_selected)
        self.task_list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.task_list.customContextMenuRequested.connect(self.show_task_context_menu)
        tasks_layout.addWidget(self.task_list, 1)

        bottom_splitter.addWidget(tasks_panel)

        task_subtask_panel = QWidget()
        task_subtask_layout = QVBoxLayout(task_subtask_panel)
        task_subtask_layout.setContentsMargins(0, 0, 0, 0)
        task_subtask_layout.setSpacing(8)

        task_header_row = QHBoxLayout()
        task_header_row.setSpacing(6)
        self.task_header_panel = PanelHeader("TASK")
        task_header_row.addWidget(self.task_header_panel, 1)
        task_subtask_layout.addLayout(task_header_row)

        self.task_subtask_splitter = QSplitter(Qt.Vertical)
        self.task_subtask_splitter.setChildrenCollapsible(False)
        self.task_subtask_splitter.setHandleWidth(8)

        self.task_header = TaskHeaderWidget(self)
        self.task_header.set_callbacks(
            self.toggle_task_status,
            self.edit_task_by_id,
            self.delete_task_by_id
        )

        task_header_section = QWidget()
        task_header_section_layout = QVBoxLayout(task_header_section)
        task_header_section_layout.setContentsMargins(0, 0, 0, 0)
        task_header_section_layout.setSpacing(0)
        task_header_section_layout.addWidget(self.task_header)

        self.task_subtask_splitter.addWidget(task_header_section)

        subtasks_section = QWidget()
        subtasks_section_layout = QVBoxLayout(subtasks_section)
        subtasks_section_layout.setContentsMargins(0, 0, 0, 0)
        subtasks_section_layout.setSpacing(8)

        subtasks_header_row = QHBoxLayout()
        subtasks_header_row.setSpacing(6)
        self.subtasks_header = PanelHeader("SUBTASKS")
        subtasks_header_row.addWidget(self.subtasks_header, 1)

        self.btn_clear_completed_subtasks = self._make_flat_button(
            "Clear Completed (0)", "#3a3f48", "#4a505b"
        )
        self.btn_clear_completed_subtasks.clicked.connect(
            self.clear_completed_subtasks_in_current_task
        )
        self.btn_clear_completed_subtasks.setEnabled(False)
        subtasks_header_row.addWidget(self.btn_clear_completed_subtasks)

        self.btn_new_subtask = self._make_flat_button("+ Add", "#2a8f5e", "#34a56e")
        self.btn_new_subtask.clicked.connect(self.create_subtask_in_current_task)
        subtasks_header_row.addWidget(self.btn_new_subtask)

        subtasks_section_layout.addLayout(subtasks_header_row)

        self.subtask_search_input = QLineEdit(self)
        self.subtask_search_input.setPlaceholderText("Search subtasks...")
        self.subtask_search_input.setClearButtonEnabled(True)
        self.subtask_search_input.textChanged.connect(self.on_subtask_search_changed)
        self.subtask_search_input.setStyleSheet("""
            QLineEdit {
                background-color: #1c1f24;
                border: 1px solid #2f343d;
                border-radius: 4px;
                padding: 5px 10px;
                font-size: 12px;
                color: #ffffff;
            }
            QLineEdit:focus {
                border: 1px solid #2a6fb0;
            }
        """)
        subtasks_section_layout.addWidget(self.subtask_search_input)

        self.subtask_list = SubtaskListWidget(self)
        self.subtask_list.manager = self.manager
        self.subtask_list.subtask_selected.connect(self.on_subtask_selected)
        self.subtask_list.subtask_toggled.connect(self.toggle_subtask_status)
        self.subtask_list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.subtask_list.customContextMenuRequested.connect(self.show_subtask_context_menu)
        subtasks_section_layout.addWidget(self.subtask_list, 1)

        self.task_subtask_splitter.addWidget(subtasks_section)

        self.task_subtask_splitter.setStretchFactor(0, 0)
        self.task_subtask_splitter.setStretchFactor(1, 1)
        self.task_subtask_splitter.setSizes([220, 380])

        task_subtask_layout.addWidget(self.task_subtask_splitter, 1)

        bottom_splitter.addWidget(task_subtask_panel)

        bottom_splitter.setStretchFactor(0, 1)
        bottom_splitter.setStretchFactor(1, 1)
        bottom_splitter.setSizes([480, 480])

        self.right_splitter.addWidget(bottom_splitter)
        self.right_splitter.setStretchFactor(0, 0)
        self.right_splitter.setStretchFactor(1, 1)
        self.right_splitter.setSizes([230, 550])

        layout.addWidget(self.right_splitter, 1)

        return panel

    def _make_flat_button(self, text, bg, bg_hover):
        btn = QPushButton(text)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFlat(True)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                color: #ffffff;
                font-weight: bold;
                font-size: 11px;
                padding: 5px 12px;
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {bg_hover};
            }}
            QPushButton:pressed {{
                background-color: #23262c;
            }}
            QPushButton:disabled {{
                background-color: #23262c;
                color: #5a606b;
            }}
        """)
        return btn

    def setup_status_bar(self):
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.setStyleSheet("""
            QStatusBar {
                background-color: #14171b;
                color: #7f8794;
                border-top: 1px solid #1f2227;
            }
        """)

        self.mini_stats = StatisticsWidget(self)
        self.status_bar.addPermanentWidget(self.mini_stats)

        self.status_bar.showMessage('Ready')

    def _update_panel_counters(self):
        all_projects = self.manager.get_all_projects()
        self.projects_header.set_title_with_count("PROJECTS", len(all_projects))

        all_ideas = self.manager.get_all_ideas()
        self.ideas_header.set_title_with_count("IDEAS", len(all_ideas))

        if self.current_project_id:
            tasks = self.manager.get_tasks_by_project(self.current_project_id)
            self.tasks_header.set_title_with_count("TASKS", len(tasks))
        else:
            self.tasks_header.set_title_plain("TASKS")

        if self.current_task_id:
            subtasks = self.manager.get_subtasks_by_task(self.current_task_id)
            self.subtasks_header.set_title_with_count("SUBTASKS", len(subtasks))
        else:
            self.subtasks_header.set_title_plain("SUBTASKS")

    def _update_clear_completed_button(self):
        if not self.current_project_id:
            self.btn_clear_completed.setText("Clear Completed (0)")
            self.btn_clear_completed.setEnabled(False)
            return

        tasks = self.manager.get_tasks_by_project(self.current_project_id)
        completed_count = sum(1 for task in tasks if task.completed)
        self.btn_clear_completed.setText(f"Clear Completed ({completed_count})")
        self.btn_clear_completed.setEnabled(completed_count > 0)

    def _update_clear_completed_subtasks_button(self):
        if not self.current_task_id:
            self.btn_clear_completed_subtasks.setText("Clear Completed (0)")
            self.btn_clear_completed_subtasks.setEnabled(False)
            return

        subtasks = self.manager.get_subtasks_by_task(self.current_task_id)
        completed_count = sum(1 for subtask in subtasks if subtask.completed)
        self.btn_clear_completed_subtasks.setText(f"Clear Completed ({completed_count})")
        self.btn_clear_completed_subtasks.setEnabled(completed_count > 0)

    def _get_filtered_projects(self):
        projects = self.manager.get_all_projects()
        if not self._project_search_text:
            return projects

        search = self._project_search_text.lower()
        filtered = []
        for project in projects:
            name = (project.name or "").lower()
            description = (project.description or "").lower()
            if search in name or search in description:
                filtered.append(project)
        return filtered

    def _get_filtered_tasks(self, project_id):
        tasks = self.manager.get_tasks_by_project(project_id)
        if not self._task_search_text:
            return tasks

        search = self._task_search_text.lower()
        filtered = []
        for task in tasks:
            title = (task.title or "").lower()
            description = (task.description or "").lower()
            if search in title or search in description:
                filtered.append(task)
        return filtered

    def _get_filtered_subtasks(self, task_id):
        subtasks = self.manager.get_subtasks_by_task(task_id)
        if not self._subtask_search_text:
            return subtasks

        search = self._subtask_search_text.lower()
        filtered = []
        for subtask in subtasks:
            title = (subtask.title or "").lower()
            if search in title:
                filtered.append(subtask)
        return filtered

    def _get_filtered_ideas(self):
        ideas = self.manager.get_all_ideas()
        if not self._idea_search_text:
            return ideas

        search = self._idea_search_text.lower()
        filtered = []
        for idea in ideas:
            text = (idea.text or "").lower()
            if search in text:
                filtered.append(idea)
        return filtered

    def on_project_search_changed(self, text):
        self._project_search_text = text.strip()
        self._reload_projects_only()

    def on_task_search_changed(self, text):
        self._task_search_text = text.strip()
        self._reload_tasks_only()

    def on_subtask_search_changed(self, text):
        self._subtask_search_text = text.strip()
        self._reload_subtasks_only()

    def on_idea_search_changed(self, text):
        self._idea_search_text = text.strip()
        self._reload_ideas_only()

    def _reload_projects_only(self):
        if self._updating:
            return

        self._updating = True

        projects = self._get_filtered_projects()
        self.project_list.load_projects(projects, self.manager)

        if self.current_project_id:
            self.project_list.set_current_id(self.current_project_id)
        elif projects:
            self.current_project_id = projects[0].id
            self.project_list.set_current_id(self.current_project_id)

        self._updating = False

    def _reload_tasks_only(self):
        if self._updating:
            return

        if not self.current_project_id:
            return

        self._updating = True

        tasks = self._get_filtered_tasks(self.current_project_id)
        self.task_list.load_tasks(tasks)

        if self.current_task_id:
            self.task_list.set_current_id(self.current_task_id)
        elif tasks:
            self.current_task_id = tasks[0].id
            self.task_list.set_current_id(self.current_task_id)

        self._updating = False

    def _reload_subtasks_only(self):
        if self._updating:
            return

        if not self.current_task_id:
            return

        self._updating = True

        subtasks = self._get_filtered_subtasks(self.current_task_id)
        self.subtask_list.load_subtasks(subtasks)

        self._update_clear_completed_subtasks_button()

        self._updating = False

    def _reload_ideas_only(self):
        if self._updating:
            return

        self._updating = True

        self._reload_ideas()

        self._updating = False

    def _reload_ideas(self):
        ideas = self._get_filtered_ideas()
        self.idea_list.load_ideas(ideas)

        valid_ids = {idea.id for idea in ideas}
        if self.current_idea_id not in valid_ids:
            self.current_idea_id = None

        self.idea_list.set_current_id(self.current_idea_id)
        self.ideas_header.set_title_with_count("IDEAS", len(self.manager.get_all_ideas()))

    def _reload_preserving_selection(self, project_id=None, task_id=None):
        if self._updating:
            return

        self._updating = True

        if project_id is None:
            project_id = self.current_project_id
        if task_id is None:
            task_id = self.current_task_id

        projects = self._get_filtered_projects()
        self.project_list.load_projects(projects, self.manager)

        project_exists = project_id and self.manager.get_project(project_id)
        if not project_exists and projects:
            project_id = projects[0].id
        elif not projects:
            project_id = None

        self.current_project_id = project_id
        self.current_task_id = task_id

        if project_id:
            self.project_progress_widget.update_progress(
                self.manager.get_project(project_id), self.manager
            )

            self.project_list.set_current_id(project_id)

            tasks = self._get_filtered_tasks(project_id)
            self.task_list.load_tasks(tasks)

            task_exists = task_id and self.manager.get_task(task_id) and \
                          self.manager.get_task(task_id).project_id == project_id

            if not task_exists and tasks:
                task_id = tasks[0].id
            elif not tasks:
                task_id = None

            self.current_task_id = task_id

            if task_id:
                self.task_list.set_current_id(task_id)
                task = self.manager.get_task(task_id)
                self.task_header.update_task(task, self.manager)

                subtasks = self._get_filtered_subtasks(task_id)
                self.subtask_list.load_subtasks(subtasks)
            else:
                self.task_list.set_current_id(None)
                self.task_header.update_task(None, self.manager)
                self.subtask_list.load_subtasks([])
        else:
            self.project_progress_widget.show_empty()
            self.project_list.set_current_id(None)
            self.task_list.load_tasks([])
            self.task_header.update_task(None, self.manager)
            self.subtask_list.load_subtasks([])

        self._update_clear_completed_button()
        self._update_clear_completed_subtasks_button()
        self._reload_ideas()
        self._update_panel_counters()
        self.update_statistics()

        self._updating = False

    def on_project_selected(self, project_id: str):
        if self._updating:
            return
        self.current_project_id = project_id
        self.current_task_id = None
        self._reload_preserving_selection(project_id=project_id, task_id=None)

    def on_task_selected(self, task_id: str):
        if self._updating:
            return
        self.current_task_id = task_id
        task = self.manager.get_task(task_id)
        if not task:
            self._update_panel_counters()
            return

        self.task_header.update_task(task, self.manager)
        subtasks = self._get_filtered_subtasks(task_id)
        self.subtask_list.load_subtasks(subtasks)
        self._update_clear_completed_subtasks_button()
        self._update_panel_counters()

    def on_subtask_selected(self, subtask_id: str):
        pass

    def on_idea_selected(self, idea_id: str):
        self.current_idea_id = idea_id

    def create_idea(self):
        dialog = IdeaDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_idea_data()
            if not data['text']:
                QMessageBox.warning(self, 'Error', 'Idea text is required')
                return

            idea = self.manager.create_idea(**data)
            self.current_idea_id = idea.id
            self._reload_ideas()
            self._update_panel_counters()
            self.update_statistics()
            self.status_bar.showMessage('Idea added', 2000)

    def edit_current_idea(self):
        if not self.current_idea_id:
            self.status_bar.showMessage('No idea selected', 2000)
            return
        self.edit_idea_by_id(self.current_idea_id)

    def delete_current_idea(self):
        if not self.current_idea_id:
            self.status_bar.showMessage('No idea selected', 2000)
            return
        self.delete_idea_by_id(self.current_idea_id)

    def edit_idea_by_id(self, idea_id: str):
        idea = self.manager.get_idea(idea_id)
        if not idea:
            return

        self.current_idea_id = idea_id

        dialog = IdeaDialog(self, idea=idea)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_idea_data()
            if not data['text']:
                QMessageBox.warning(self, 'Error', 'Idea text is required')
                return

            self.manager.update_idea(idea.id, **data)
            self.current_idea_id = idea.id
            self._reload_ideas()
            self._update_panel_counters()
            self.update_statistics()
            self.status_bar.showMessage('Idea updated', 2000)

    def delete_idea_by_id(self, idea_id: str):
        idea = self.manager.get_idea(idea_id)
        if not idea:
            return

        preview = idea.text if len(idea.text) <= 60 else f"{idea.text[:57]}..."

        reply = QMessageBox.question(
            self, 'Confirm Delete',
            f'Delete idea "{preview}"?',
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.manager.delete_idea(idea.id)
            if self.current_idea_id == idea.id:
                self.current_idea_id = None
            self._reload_ideas()
            self._update_panel_counters()
            self.update_statistics()
            self.status_bar.showMessage('Idea deleted', 2000)

    def show_idea_context_menu(self, position):
        item = self.idea_list.itemAt(position)
        menu = QMenu()

        if item:
            idea_id = item.data(Qt.UserRole)
            if idea_id:
                edit_action = QAction("Edit Idea", self)
                edit_action.triggered.connect(lambda: self.edit_idea_by_id(idea_id))
                menu.addAction(edit_action)

                delete_action = QAction("Delete Idea", self)
                delete_action.triggered.connect(lambda: self.delete_idea_by_id(idea_id))
                menu.addAction(delete_action)

                menu.addSeparator()

        new_action = QAction("New Idea", self)
        new_action.triggered.connect(self.create_idea)
        menu.addAction(new_action)

        menu.exec_(self.idea_list.viewport().mapToGlobal(position))

    def create_project(self):
        dialog = ProjectDialog(self, manager=self.manager)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_project_data()
            if not data['name']:
                QMessageBox.warning(self, 'Error', 'Project name is required')
                return

            project = self.manager.create_project(**data)
            self._reload_preserving_selection(project_id=project.id, task_id=None)

    def edit_current_project(self):
        if not self.current_project_id:
            self.status_bar.showMessage('No project selected', 2000)
            return

        project = self.manager.get_project(self.current_project_id)
        if not project:
            return

        dialog = ProjectDialog(self, project=project, manager=self.manager)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_project_data()
            if not data['name']:
                QMessageBox.warning(self, 'Error', 'Project name is required')
                return

            self.manager.update_project(project.id, **data)
            self._reload_preserving_selection(project_id=project.id)

    def delete_current_project(self):
        if not self.current_project_id:
            self.status_bar.showMessage('No project selected', 2000)
            return

        project = self.manager.get_project(self.current_project_id)
        if not project:
            return

        reply = QMessageBox.question(
            self, 'Confirm Delete',
            f'Delete project "{project.name}" and all its tasks/subtasks?',
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.manager.delete_project(project.id)
            self._reload_preserving_selection(project_id=None, task_id=None)

    def show_project_context_menu(self, position):
        item = self.project_list.itemAt(position)
        menu = QMenu()

        if item:
            project_id = item.data(Qt.UserRole)
            if project_id:
                edit_action = QAction("Edit Project", self)
                edit_action.triggered.connect(lambda: self.edit_project_by_id(project_id))
                menu.addAction(edit_action)

                delete_action = QAction("Delete Project", self)
                delete_action.triggered.connect(lambda: self.delete_project_by_id(project_id))
                menu.addAction(delete_action)

                menu.addSeparator()

                export_md_action = QAction("Export to Markdown...", self)
                export_md_action.triggered.connect(
                    lambda: self.export_project_to_markdown_by_id(project_id)
                )
                menu.addAction(export_md_action)

                menu.addSeparator()

        new_action = QAction("New Project", self)
        new_action.triggered.connect(self.create_project)
        menu.addAction(new_action)

        menu.exec_(self.project_list.viewport().mapToGlobal(position))

    def edit_project_by_id(self, project_id: str):
        if self.current_project_id != project_id:
            self.current_project_id = project_id
            self.current_task_id = None
            self._reload_preserving_selection(project_id=project_id, task_id=None)
        self.edit_current_project()

    def delete_project_by_id(self, project_id: str):
        if self.current_project_id != project_id:
            self.current_project_id = project_id
            self.current_task_id = None
            self._reload_preserving_selection(project_id=project_id, task_id=None)
        self.delete_current_project()

    def create_task_in_current_project(self):
        if not self.current_project_id:
            QMessageBox.warning(self, 'Error', 'Please select a project first')
            return

        dialog = TaskDialog(self, manager=self.manager, project_id=self.current_project_id)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_task_data()
            if not data['title']:
                QMessageBox.warning(self, 'Error', 'Task title is required')
                return

            task = self.manager.create_task(**data)
            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=task.id
            )

    def edit_current_task(self):
        if not self.current_task_id:
            self.status_bar.showMessage('No task selected', 2000)
            return
        self.edit_task_by_id(self.current_task_id)

    def delete_current_task(self):
        if not self.current_task_id:
            self.status_bar.showMessage('No task selected', 2000)
            return
        self.delete_task_by_id(self.current_task_id)

    def show_task_context_menu(self, position):
        item = self.task_list.itemAt(position)
        menu = QMenu()

        if item:
            task_id = item.data(Qt.UserRole)
            if task_id:
                task = self.manager.get_task(task_id)
                if task:
                    toggle_action = QAction(
                        "Mark as Pending" if task.completed else "Mark as Complete",
                        self
                    )
                    toggle_action.triggered.connect(lambda: self.toggle_task_status(task_id))
                    menu.addAction(toggle_action)

                    menu.addSeparator()

                    edit_action = QAction("Edit Task", self)
                    edit_action.triggered.connect(lambda: self.edit_task_by_id(task_id))
                    menu.addAction(edit_action)

                    delete_action = QAction("Delete Task", self)
                    delete_action.triggered.connect(lambda: self.delete_task_by_id(task_id))
                    menu.addAction(delete_action)

                    menu.addSeparator()

        new_action = QAction("New Task", self)
        new_action.triggered.connect(self.create_task_in_current_project)
        menu.addAction(new_action)

        menu.exec_(self.task_list.viewport().mapToGlobal(position))

    def toggle_task_status(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            return

        task.toggle_complete()
        self.manager.update_task(task_id, completed=task.completed)

        self._reload_preserving_selection(
            project_id=self.current_project_id, task_id=task_id
        )

    def edit_task_by_id(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            return

        dialog = TaskDialog(self, task=task, manager=self.manager)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_task_data()
            if not data['title']:
                QMessageBox.warning(self, 'Error', 'Task title is required')
                return

            self.manager.update_task(task.id, **data)
            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=task_id
            )

    def delete_task_by_id(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            return

        reply = QMessageBox.question(
            self, 'Confirm Delete',
            f'Delete task "{task.title}" and all its subtasks?',
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.manager.delete_task(task.id)
            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=None
            )

    def clear_completed_tasks_in_current_project(self):
        if not self.current_project_id:
            return

        tasks = self.manager.get_tasks_by_project(self.current_project_id)
        completed_tasks = [task for task in tasks if task.completed]

        if not completed_tasks:
            QMessageBox.information(self, 'Info', 'No completed tasks to clear')
            return

        reply = QMessageBox.question(
            self, 'Clear Completed Tasks',
            f'Clear {len(completed_tasks)} completed task(s)?\n\n'
            'This action cannot be undone.',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            for task in completed_tasks:
                self.manager.delete_task(task.id)

            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=None
            )

    def clear_completed_subtasks_in_current_task(self):
        if not self.current_task_id:
            return

        subtasks = self.manager.get_subtasks_by_task(self.current_task_id)
        completed_subtasks = [subtask for subtask in subtasks if subtask.completed]

        if not completed_subtasks:
            QMessageBox.information(self, 'Info', 'No completed subtasks to clear')
            return

        reply = QMessageBox.question(
            self, 'Clear Completed Subtasks',
            f'Clear {len(completed_subtasks)} completed subtask(s)?\n\n'
            'This action cannot be undone.',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            for subtask in completed_subtasks:
                self.manager.delete_subtask(subtask.id)

            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=self.current_task_id
            )
            self.status_bar.showMessage(
                f'Cleared {len(completed_subtasks)} completed subtask(s)', 3000
            )

    def create_subtask_in_current_task(self):
        if not self.current_task_id:
            QMessageBox.warning(self, 'Error', 'Please select a task first')
            return

        task = self.manager.get_task(self.current_task_id)
        if not task:
            return

        dialog = SubTaskDialog(
            self,
            manager=self.manager,
            task_id=task.id,
            project_id=task.project_id
        )

        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_subtask_data()
            if not data['title']:
                QMessageBox.warning(self, 'Error', 'Subtask title is required')
                return

            self.manager.create_subtask(**data)
            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=self.current_task_id
            )

    def show_subtask_context_menu(self, position):
        item = self.subtask_list.itemAt(position)
        menu = QMenu()

        if item:
            subtask_id = item.data(Qt.UserRole)
            if subtask_id:
                subtask = self.manager.get_subtask(subtask_id)
                if subtask:
                    toggle_action = QAction(
                        "Mark as Pending" if subtask.completed else "Mark as Complete",
                        self
                    )
                    toggle_action.triggered.connect(lambda: self.toggle_subtask_status(subtask_id))
                    menu.addAction(toggle_action)

                    menu.addSeparator()

                    edit_action = QAction("Edit Subtask", self)
                    edit_action.triggered.connect(lambda: self.edit_subtask_by_id(subtask_id))
                    menu.addAction(edit_action)

                    delete_action = QAction("Delete Subtask", self)
                    delete_action.triggered.connect(lambda: self.delete_subtask_by_id(subtask_id))
                    menu.addAction(delete_action)

                    menu.addSeparator()

        new_action = QAction("New Subtask", self)
        new_action.triggered.connect(self.create_subtask_in_current_task)
        menu.addAction(new_action)

        menu.exec_(self.subtask_list.viewport().mapToGlobal(position))

    def toggle_subtask_status(self, subtask_id: str):
        subtask = self.manager.get_subtask(subtask_id)
        if not subtask:
            return

        subtask.toggle_complete()
        self.manager.update_subtask(subtask_id, completed=subtask.completed)

        self._reload_preserving_selection(
            project_id=self.current_project_id, task_id=self.current_task_id
        )

    def edit_subtask_by_id(self, subtask_id: str):
        subtask = self.manager.get_subtask(subtask_id)
        if not subtask:
            return

        dialog = SubTaskDialog(self, subtask=subtask, manager=self.manager)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_subtask_data()
            if not data['title']:
                QMessageBox.warning(self, 'Error', 'Subtask title is required')
                return

            self.manager.update_subtask(subtask_id, **data)
            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=self.current_task_id
            )

    def delete_subtask_by_id(self, subtask_id: str):
        subtask = self.manager.get_subtask(subtask_id)
        if not subtask:
            return

        reply = QMessageBox.question(
            self, 'Confirm Delete',
            f'Delete subtask "{subtask.title}"?',
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.manager.delete_subtask(subtask_id)
            self._reload_preserving_selection(
                project_id=self.current_project_id, task_id=self.current_task_id
            )

    def refresh_view(self):
        self.manager.load_data()
        self._reload_preserving_selection(
            project_id=self.current_project_id, task_id=self.current_task_id
        )
        self.status_bar.showMessage('View refreshed', 3000)

    def update_statistics(self):
        stats = self.manager.get_statistics()
        self.mini_stats.update_stats(stats)

    def export_project_to_markdown(self):
        if not self.current_project_id:
            self.status_bar.showMessage('No project selected', 2000)
            return

        project = self.manager.get_project(self.current_project_id)
        if not project:
            return

        self.export_project_to_markdown_by_id(project.id)

    def export_project_to_markdown_by_id(self, project_id: str):
        project = self.manager.get_project(project_id)
        if not project:
            return

        home_dir = str(Path.home())
        safe_name = "".join(
            c if c.isalnum() or c in " -_." else "_" for c in project.name
        ).strip() or "project"
        default_file_name = os.path.join(home_dir, f"{safe_name}.md")

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Project to Markdown", default_file_name,
            "Markdown Files (*.md);;All Files (*)"
        )
        if not file_path:
            return
        if not file_path.endswith('.md'):
            file_path += '.md'

        try:
            result = self.manager.export_project_to_markdown(project_id, file_path)
            if result.get('success'):
                message = (
                    f"Project exported!\n\n"
                    f"File: {result['export_path']}\n"
                    f"Size: {result['export_size'] / 1024:.1f} KB"
                )
                QMessageBox.information(self, "Export Complete", message)
                self.status_bar.showMessage(
                    f'Project exported to {file_path}', 3000
                )
            else:
                QMessageBox.critical(
                    self, "Export Error",
                    f"Export failed:\n\n{result.get('error', 'Unknown error')}"
                )
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Export failed:\n\n{str(e)}")

    def import_data(self):
        home_dir = str(Path.home())
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Import Data", home_dir, "JSON Files (*.json);;All Files (*)"
        )
        if not file_path:
            return

        reply = QMessageBox.warning(
            self, "Import Data",
            "This will REPLACE all current data with imported data!\n\n"
            "Current data will be lost. Are you sure?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return

        try:
            result = self.manager.import_data(file_path)

            if not result.get('success'):
                QMessageBox.critical(
                    self, "Import Error",
                    f"Import failed:\n\n{result.get('error', 'Unknown error')}"
                )
                return

            self.manager.load_data()
            self.current_project_id = None
            self.current_task_id = None
            self.current_idea_id = None
            self._reload_preserving_selection(project_id=None, task_id=None)

            items = result.get('imported_items', {})
            message = "Import successful!\n\n"
            if items.get('projects', 0) > 0:
                message += f"Projects: {items.get('projects', 0)}\n"
            if items.get('tasks', 0) > 0:
                message += f"Tasks: {items.get('tasks', 0)}\n"
            if items.get('subtasks', 0) > 0:
                message += f"Subtasks: {items.get('subtasks', 0)}\n"
            if items.get('ideas', 0) > 0:
                message += f"Ideas: {items.get('ideas', 0)}\n"
            QMessageBox.information(self, "Import Complete", message)

        except Exception as e:
            QMessageBox.critical(self, "Import Error", f"Import failed:\n\n{str(e)}")

    def export_data(self):
        home_dir = str(Path.home())
        default_file_name = os.path.join(
            home_dir,
            f"projects_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Data", default_file_name, "JSON Files (*.json);;All Files (*)"
        )
        if not file_path:
            return
        if not file_path.endswith('.json'):
            file_path += '.json'
        try:
            result = self.manager.export_data(file_path)
            if result['success']:
                message = (
                    f"Export successful!\n\n"
                    f"File: {result['export_path']}\n"
                    f"Size: {result['export_size'] / 1024:.1f} KB"
                )
                QMessageBox.information(self, "Export Complete", message)
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Export failed:\n\n{str(e)}")

    def show_about(self):
        from smart_project_manager.ui.dialogs.about_dialog import AboutDialog
        dialog = AboutDialog(self)
        dialog.exec_()

    def show_help(self):
        from smart_project_manager.ui.dialogs.help_dialog import HelpDialog
        dialog = HelpDialog(self)
        dialog.exec_()

    def show_shortcuts(self):
        from smart_project_manager.ui.dialogs.shortcuts_dialog import ShortcutsDialog
        dialog = ShortcutsDialog(self)
        dialog.exec_()

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self, 'Exit', 'Are you sure you want to exit?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()
