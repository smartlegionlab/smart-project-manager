# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from PyQt5.QtCore import QSettings, Qt
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QAction, QDesktopWidget, QDialog, QFileDialog, QHBoxLayout, QInputDialog,
    QMainWindow, QMenu, QMessageBox, QSplitter, QStackedWidget, QStatusBar,
    QVBoxLayout, QWidget
)

from smart_project_manager.core.managers.project_manager import ProjectManager
from smart_project_manager.ui import theme
from smart_project_manager.ui.dialogs.confirm_dialog import confirm_destructive
from smart_project_manager.ui.dialogs.idea_dialog import IdeaDialog
from smart_project_manager.ui.dialogs.project_dialog import ProjectDialog
from smart_project_manager.ui.dialogs.subtask_dialog import SubTaskDialog
from smart_project_manager.ui.dialogs.task_dialog import TaskDialog
from smart_project_manager.ui.views.ideas_view import IdeasView
from smart_project_manager.ui.views.overview_view import OverviewView
from smart_project_manager.ui.views.project_view import ProjectView
from smart_project_manager.ui.views.sidebar import Sidebar
from smart_project_manager.ui.views.top_bar import TopBar
from smart_project_manager.ui.widgets.command_palette import CommandPalette
from smart_project_manager.ui.widgets.statistic_widget import StatisticsWidget
from smart_project_manager.ui.widgets.undo_toast import UndoToast


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.manager = ProjectManager()
        self.settings = QSettings("SmartLegionLab", "Smart Project Manager")

        self.current_project_id: Optional[str] = None
        self.current_task_id: Optional[str] = None
        self.current_idea_id: Optional[str] = None

        self._active_view = "overview"
        self._task_search_text = ""
        self._subtask_search_text = ""
        self._idea_search_text = ""
        self._task_filter = "all"
        self._subtask_filter = "all"
        self._undo_snapshot = None
        self._focus_mode = False

        self.setWindowTitle('Smart Project Manager')
        self.setMinimumSize(1060, 680)
        self.resize(1380, 860)

        self.setup_application_icon()
        self.setStyleSheet(theme.app_style())

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.setup_menu_bar()
        self.setup_ui()
        self.setup_status_bar()

        self.undo_toast = UndoToast(self.central_widget)
        self.undo_toast.undo_clicked.connect(self.undo_last_action)

        self._restore_layout()
        self._restore_selection_state()
        self._reload_all()
        self.show_overview()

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

        undo_action = QAction('Undo Last Delete or Clear', self)
        undo_action.setShortcut('Ctrl+Z')
        undo_action.triggered.connect(self.undo_last_action)
        edit_menu.addAction(undo_action)

        edit_menu.addSeparator()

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

        overview_action = QAction('Overview', self)
        overview_action.setShortcut('Ctrl+1')
        overview_action.triggered.connect(self.show_overview)
        view_menu.addAction(overview_action)

        project_action = QAction('Current Project', self)
        project_action.setShortcut('Ctrl+2')
        project_action.triggered.connect(self.show_current_project)
        view_menu.addAction(project_action)

        ideas_action = QAction('Ideas', self)
        ideas_action.setShortcut('Ctrl+3')
        ideas_action.triggered.connect(self.show_ideas)
        view_menu.addAction(ideas_action)

        view_menu.addSeparator()

        palette_action = QAction('Command Palette...', self)
        palette_action.setShortcut('Ctrl+K')
        palette_action.triggered.connect(self.show_command_palette)
        view_menu.addAction(palette_action)

        search_action = QAction('Global Search...', self)
        search_action.setShortcut('Ctrl+F')
        search_action.triggered.connect(self.show_command_palette)
        view_menu.addAction(search_action)

        focus_action = QAction('Toggle Focus Mode', self)
        focus_action.setShortcut('Ctrl+B')
        focus_action.triggered.connect(self.toggle_focus_mode)
        view_menu.addAction(focus_action)

        stats_action = QAction('Toggle Statistics', self)
        stats_action.setShortcut('Ctrl+Shift+H')
        stats_action.triggered.connect(self.toggle_statistics)
        view_menu.addAction(stats_action)

        view_menu.addSeparator()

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
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.shell_splitter = QSplitter(Qt.Horizontal)
        self.shell_splitter.setChildrenCollapsible(False)
        self.shell_splitter.setHandleWidth(2)
        self.shell_splitter.setStyleSheet(
            f"QSplitter::handle {{ background-color: {theme.BORDER}; }}"
        )

        self.sidebar = Sidebar(self)
        self.sidebar.overview_requested.connect(self.show_overview)
        self.sidebar.ideas_requested.connect(self.show_ideas)
        self.sidebar.project_requested.connect(self.open_project)
        self.sidebar.new_project_requested.connect(self.create_project)
        self.shell_splitter.addWidget(self.sidebar)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.top_bar = TopBar(self)
        self.top_bar.overview_clicked.connect(self.show_overview)
        self.top_bar.project_clicked.connect(self.close_inspector)
        self.top_bar.task_clicked.connect(self.close_inspector)
        self.top_bar.back_clicked.connect(self._on_back)
        self.top_bar.search_clicked.connect(self.show_command_palette)
        self.top_bar.focus_clicked.connect(self.toggle_focus_mode)
        content_layout.addWidget(self.top_bar)

        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack, 1)

        self.overview_view = OverviewView(self)
        self.overview_view.project_requested.connect(self.open_project)
        self.overview_view.new_project_requested.connect(self.create_project)
        self.stack.addWidget(self.overview_view)

        self.project_view = ProjectView(self)
        self._connect_project_view()
        self.stack.addWidget(self.project_view)

        self.ideas_view = IdeasView(self)
        self._connect_ideas_view()
        self.stack.addWidget(self.ideas_view)

        self.shell_splitter.addWidget(content)
        self.shell_splitter.setStretchFactor(0, 0)
        self.shell_splitter.setStretchFactor(1, 1)
        self.shell_splitter.setSizes([240, 1140])

        main_layout.addWidget(self.shell_splitter)

    def _connect_project_view(self):
        view = self.project_view
        view.task_selected.connect(self.open_task)
        view.task_toggled.connect(self.toggle_task_status)
        view.task_activated.connect(self.open_task)
        view.task_edit_requested.connect(self.edit_task_by_id)
        view.task_delete_requested.connect(self.delete_task_by_id)
        view.new_task_requested.connect(self.create_task_in_current_project)
        view.quick_add_task_requested.connect(self.quick_add_task)
        view.task_search_changed.connect(self.on_task_search_changed)
        view.task_filter_changed.connect(self.on_task_filter_changed)
        view.clear_completed_requested.connect(self.clear_completed_tasks_in_current_project)
        view.project_edit_requested.connect(self.edit_current_project)
        view.project_delete_requested.connect(self.delete_current_project)
        view.inspector_close_requested.connect(self.close_inspector)
        view.subtask_toggled.connect(self.toggle_subtask_status)
        view.subtask_activated.connect(self.edit_subtask_by_id)
        view.subtask_edit_requested.connect(self.edit_subtask_by_id)
        view.subtask_delete_requested.connect(self.delete_subtask_by_id)
        view.subtask_quick_add_requested.connect(self.quick_add_subtask)
        view.subtask_filter_changed.connect(self.on_subtask_filter_changed)
        view.subtask_search_changed.connect(self.on_subtask_search_changed)
        view.task_list.customContextMenuRequested.connect(self.show_task_context_menu)
        view.inspector.subtask_list.customContextMenuRequested.connect(
            self.show_subtask_context_menu
        )

    def _connect_ideas_view(self):
        view = self.ideas_view
        view.idea_selected.connect(self.on_idea_selected)
        view.idea_activated.connect(self.edit_idea_by_id)
        view.idea_edit_requested.connect(self.edit_idea_by_id)
        view.idea_delete_requested.connect(self.delete_idea_by_id)
        view.idea_task_requested.connect(self.create_task_from_idea)
        view.idea_project_requested.connect(self.create_project_from_idea)
        view.quick_add_requested.connect(self.quick_add_idea)
        view.search_changed.connect(self.on_idea_search_changed)
        view.idea_list.customContextMenuRequested.connect(self.show_idea_context_menu)

    def setup_status_bar(self):
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.setStyleSheet(f"""
            QStatusBar {{
                background-color: {theme.BACKGROUND};
                color: {theme.TEXT_MUTED};
                border-top: 1px solid {theme.BORDER};
            }}
            QStatusBar::item {{
                border: none;
            }}
        """)

        self.stats_bar = StatisticsWidget(self)
        self.stats_bar.setObjectName("statsBar")
        self.stats_bar.setFixedHeight(32)
        self.stats_bar.setStyleSheet(f"""
            QWidget#statsBar {{
                background-color: transparent;
            }}
        """)
        self.status_bar.addPermanentWidget(self.stats_bar)
        self.status_bar.showMessage('Ready')

    def _on_back(self):
        if self._active_view == "project" and self.project_view.is_inspector_open():
            self.close_inspector()
        else:
            self.show_overview()

    def show_overview(self):
        self._active_view = "overview"
        self.current_task_id = None
        self.project_view.close_inspector()
        self.stack.setCurrentWidget(self.overview_view)
        self.sidebar.set_active("overview")
        self.overview_view.set_data(self.manager)
        self._update_topbar()

    def show_ideas(self):
        self._active_view = "ideas"
        self.current_task_id = None
        self.project_view.close_inspector()
        self.stack.setCurrentWidget(self.ideas_view)
        self.sidebar.set_active("ideas")
        self._refresh_ideas()
        self._update_topbar()

    def show_current_project(self):
        project_id = self.current_project_id
        if not project_id or not self.manager.get_project(project_id):
            projects = self.manager.get_all_projects()
            project_id = projects[0].id if projects else None

        if project_id:
            self.open_project(project_id)
        else:
            self.show_overview()

    def open_project(self, project_id: str):
        project = self.manager.get_project(project_id)
        if not project:
            self.show_overview()
            return

        self._active_view = "project"
        self.current_project_id = project_id
        self.current_task_id = None
        self.project_view.close_inspector()
        self.stack.setCurrentWidget(self.project_view)
        self.sidebar.set_active("project", project_id)
        self._load_project_view(project_id)
        self._update_topbar()

    def open_task(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            return

        project = self.manager.get_project(task.project_id)
        if not project:
            return

        self._active_view = "project"
        self.current_project_id = project.id
        self.current_task_id = task.id
        self.stack.setCurrentWidget(self.project_view)
        self.sidebar.set_active("project", project.id)
        self._load_project_view(project.id)
        self.project_view.inspector.enable_actions(True)
        self._update_topbar()

    def close_inspector(self):
        self.current_task_id = None
        self.project_view.close_inspector()
        self._update_topbar()

    def _update_topbar(self):
        if self._active_view == "overview":
            self.top_bar.set_path("overview")
            return

        if self._active_view == "ideas":
            self.top_bar.set_path("ideas")
            return

        project = self.manager.get_project(self.current_project_id)
        if not project:
            self.top_bar.set_path("overview")
            return

        task = None
        if self.project_view.is_inspector_open() and self.current_task_id:
            task = self.manager.get_task(self.current_task_id)

        if task:
            self.top_bar.set_path("task", project.name, task.title)
        else:
            self.top_bar.set_path("project", project.name)

    def _apply_focus_mode(self, enabled: bool):
        self._focus_mode = enabled
        self.sidebar.setVisible(not enabled)
        self.top_bar.set_focus_mode(enabled)

    def toggle_focus_mode(self):
        self._apply_focus_mode(not self._focus_mode)
        self.settings.setValue("focus_mode", self._focus_mode)

    def _project_counts(self):
        active_counts = {}
        overdue_counts = {}
        today = datetime.now().date()

        for project in self.manager.get_all_projects():
            active = 0
            overdue = 0
            for task in self.manager.get_tasks_by_project(project.id):
                if task.completed:
                    continue
                active += 1
                if task.due_date:
                    try:
                        if datetime.fromisoformat(task.due_date).date() < today:
                            overdue += 1
                    except ValueError:
                        pass
            active_counts[project.id] = active
            overdue_counts[project.id] = overdue

        return active_counts, overdue_counts

    def _reload_all(self):
        self._refresh_sidebar()
        self.overview_view.set_data(self.manager)
        self._refresh_ideas()

        if self._active_view == "project":
            if self.current_project_id and self.manager.get_project(self.current_project_id):
                self._load_project_view(self.current_project_id)
            else:
                self._active_view = "overview"
                self.stack.setCurrentWidget(self.overview_view)

        self.update_statistics()
        self._update_topbar()

    def _refresh_sidebar(self):
        projects = self.manager.get_all_projects()
        active_counts, overdue_counts = self._project_counts()
        idea_count = len(self.manager.get_all_ideas())

        self.sidebar.set_counts(len(projects), idea_count)
        current_id = self.current_project_id if self._active_view == "project" else None
        self.sidebar.set_projects(projects, active_counts, overdue_counts, current_id)
        self.sidebar.set_active(self._active_view, current_id)

    def _refresh_ideas(self):
        ideas = self.manager.get_all_ideas()
        search = self._idea_search_text.lower()
        filtered = [
            idea for idea in ideas
            if not search or search in (idea.text or "").lower()
        ]

        valid_ids = {idea.id for idea in filtered}
        if self.current_idea_id not in valid_ids:
            self.current_idea_id = None

        self.ideas_view.set_ideas(filtered, len(ideas), self.current_idea_id)

    def _filtered_tasks(self, tasks):
        search = self._task_search_text.lower()
        today = datetime.now().date()

        result = []
        for task in tasks:
            if self._task_filter == "active" and task.completed:
                continue
            if self._task_filter == "done" and not task.completed:
                continue
            if self._task_filter == "overdue":
                if task.completed or not task.due_date:
                    continue
                try:
                    if datetime.fromisoformat(task.due_date).date() >= today:
                        continue
                except ValueError:
                    continue

            if search:
                title = (task.title or "").lower()
                description = (task.description or "").lower()
                if search not in title and search not in description:
                    continue

            result.append(task)
        return result

    def _task_counts(self, tasks):
        counts = {"all": len(tasks), "active": 0, "done": 0, "overdue": 0}
        today = datetime.now().date()
        for task in tasks:
            if task.completed:
                counts["done"] += 1
                continue
            counts["active"] += 1
            if task.due_date:
                try:
                    if datetime.fromisoformat(task.due_date).date() < today:
                        counts["overdue"] += 1
                except ValueError:
                    pass
        return counts

    def _filtered_subtasks(self, subtasks):
        search = self._subtask_search_text.lower()
        result = []
        for subtask in subtasks:
            if self._subtask_filter == "active" and subtask.completed:
                continue
            if self._subtask_filter == "done" and not subtask.completed:
                continue
            if search and search not in (subtask.title or "").lower():
                continue
            result.append(subtask)
        return result

    def _subtask_counts(self, subtasks):
        total = len(subtasks)
        done = sum(1 for subtask in subtasks if subtask.completed)
        return {"all": total, "active": total - done, "done": done}

    def _load_project_view(self, project_id: str):
        project = self.manager.get_project(project_id)
        if not project:
            self.show_overview()
            return

        tasks = self.manager.get_tasks_by_project(project_id)
        filtered = self._filtered_tasks(tasks)
        counts = self._task_counts(tasks)
        completed_count = counts["done"]

        self.project_view.set_project(project, self.manager)
        self.project_view.set_search_text(self._task_search_text)
        self.project_view.set_tasks(filtered, len(tasks), self._task_filter, counts)
        self.project_view.set_clear_completed(completed_count)

        if self.current_task_id:
            task = self.manager.get_task(self.current_task_id)
            if task and task.project_id == project_id:
                self._load_inspector(task.id)
            else:
                self.current_task_id = None
                self.project_view.close_inspector()
        else:
            self.project_view.close_inspector()

    def _load_inspector(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            self.close_inspector()
            return

        all_subtasks = self.manager.get_subtasks_by_task(task_id)
        filtered = self._filtered_subtasks(all_subtasks)
        counts = self._subtask_counts(all_subtasks)

        self.project_view.inspector.set_search_text(self._subtask_search_text)
        self.project_view.open_inspector(
            task, self.manager, filtered, self._subtask_filter, counts
        )
        self._update_topbar()

    def on_task_search_changed(self, text: str):
        self._task_search_text = text.strip()
        if self._active_view == "project" and self.current_project_id:
            self._load_project_view(self.current_project_id)

    def on_task_filter_changed(self, key: str):
        self._task_filter = key
        if self._active_view == "project" and self.current_project_id:
            self._load_project_view(self.current_project_id)

    def on_subtask_filter_changed(self, key: str):
        self._subtask_filter = key
        if self.current_task_id:
            self._load_inspector(self.current_task_id)

    def on_subtask_search_changed(self, text: str):
        self._subtask_search_text = text.strip()
        if self.current_task_id:
            self._load_inspector(self.current_task_id)

    def on_idea_search_changed(self, text: str):
        self._idea_search_text = text.strip()
        self._refresh_ideas()

    def on_idea_selected(self, idea_id: str):
        self.current_idea_id = idea_id

    def _reset_task_view(self):
        self._task_filter = "all"
        self._task_search_text = ""
        self.project_view.set_filter_key("all")
        self.project_view.set_search_text("")

    def _reset_subtask_view(self):
        self._subtask_filter = "all"
        self._subtask_search_text = ""
        self.project_view.inspector.filter_bar.set_current("all")
        self.project_view.inspector.set_search_text("")

    def _reset_idea_search(self):
        self._idea_search_text = ""
        self.ideas_view.set_search_text("")

    def quick_add_task(self, title: str):
        if not self.current_project_id:
            self.status_bar.showMessage('Select a project first', 2000)
            return

        self._reset_task_view()
        self.manager.create_task(
            title=title[:100],
            project_id=self.current_project_id,
            priority=3
        )
        self._reload_all()
        self.project_view.focus_quick_add()
        self.status_bar.showMessage('Task added', 2000)

    def quick_add_subtask(self, title: str):
        if not self.current_task_id:
            return

        task = self.manager.get_task(self.current_task_id)
        if not task:
            return

        self._reset_subtask_view()
        self.manager.create_subtask(
            title=title[:100],
            task_id=task.id,
            project_id=task.project_id,
            priority=3
        )
        self._reload_all()
        self.project_view.inspector.focus_quick_add()
        self.status_bar.showMessage('Subtask added', 2000)

    def quick_add_idea(self, text: str):
        self._reset_idea_search()
        idea = self.manager.create_idea(text=text[:500])
        self.current_idea_id = idea.id
        self._reload_all()
        self.ideas_view.focus_quick_add()
        self.status_bar.showMessage('Idea added', 2000)

    def create_project(self):
        dialog = ProjectDialog(self, manager=self.manager)
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_project_data()
        if not data['name']:
            QMessageBox.warning(self, 'Error', 'Project name is required')
            return

        project = self.manager.create_project(**data)
        self._reload_all()
        self.open_project(project.id)

    def edit_current_project(self):
        if not self.current_project_id:
            self.status_bar.showMessage('No project selected', 2000)
            return

        project = self.manager.get_project(self.current_project_id)
        if not project:
            return

        dialog = ProjectDialog(self, project=project, manager=self.manager)
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_project_data()
        if not data['name']:
            QMessageBox.warning(self, 'Error', 'Project name is required')
            return

        self.manager.update_project(project.id, **data)
        self._reload_all()
        if self._active_view == "project":
            self._load_project_view(project.id)

    def delete_current_project(self):
        if not self.current_project_id:
            self.status_bar.showMessage('No project selected', 2000)
            return

        project = self.manager.get_project(self.current_project_id)
        if not project:
            return

        tasks = self.manager.get_tasks_by_project(project.id)
        subtask_count = 0
        for task in tasks:
            subtask_count += len(self.manager.get_subtasks_by_task(task.id))

        preview_lines = []
        for task in tasks[:5]:
            preview_lines.append(f"- {self._shorten(task.title, 60)}")
        if len(tasks) > 5:
            preview_lines.append(f"- and {len(tasks) - 5} more")

        details_parts = []
        if tasks:
            details_parts.append(
                f"{len(tasks)} tasks and {subtask_count} subtasks will be deleted."
            )
            details_parts.extend(preview_lines)
        else:
            details_parts.append("This project has no tasks.")

        require_name = project.name if tasks else None
        if not confirm_destructive(
                self,
                title="Delete Project",
                message=(
                    f'Delete "{project.name}"? The project and all of its contents '
                    f'will be removed. You can undo immediately after.'
                ),
                details="\n".join(details_parts),
                require_text=require_name,
                confirm_label="Delete Project"
        ):
            return

        snapshot = self._project_snapshot(project.id)
        self.manager.delete_project(project.id)
        self.current_project_id = None
        self.current_task_id = None
        self._reload_all()
        self.show_overview()
        self._set_undo(snapshot, f'Project deleted: {self._shorten(project.name)}')

    def create_task_in_current_project(self):
        if not self.current_project_id:
            QMessageBox.warning(self, 'Error', 'Please select a project first')
            return

        dialog = TaskDialog(self, manager=self.manager, project_id=self.current_project_id)
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_task_data()
        if not data['title']:
            QMessageBox.warning(self, 'Error', 'Task title is required')
            return

        task = self.manager.create_task(**data)
        self._reload_all()
        self.open_task(task.id)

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

    def edit_task_by_id(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            return

        dialog = TaskDialog(self, task=task, manager=self.manager)
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_task_data()
        if not data['title']:
            QMessageBox.warning(self, 'Error', 'Task title is required')
            return

        self.manager.update_task(task.id, **data)
        self._reload_all()

    def toggle_task_status(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            return

        task.toggle_complete()
        self.manager.update_task(task_id, completed=task.completed)
        self._reload_all()

    def delete_task_by_id(self, task_id: str):
        task = self.manager.get_task(task_id)
        if not task:
            return

        subtasks = self.manager.get_subtasks_by_task(task_id)
        details = None
        if subtasks:
            details = f"{len(subtasks)} subtasks will also be deleted."

        if not confirm_destructive(
                self,
                title="Delete Task",
                message=(
                    f'Delete task "{self._shorten(task.title, 80)}"? '
                    f'You can undo immediately after.'
                ),
                details=details,
                confirm_label="Delete Task"
        ):
            return

        snapshot = self._task_snapshot(task_id)
        self.manager.delete_task(task_id)
        if self.current_task_id == task_id:
            self.current_task_id = None
            self.project_view.close_inspector()
        self._reload_all()
        self._set_undo(snapshot, f'Task deleted: {self._shorten(task.title)}')

    def clear_completed_tasks_in_current_project(self):
        if not self.current_project_id:
            return

        tasks = self.manager.get_tasks_by_project(self.current_project_id)
        completed_tasks = [task for task in tasks if task.completed]

        if not completed_tasks:
            self.status_bar.showMessage('No completed tasks to clear', 2000)
            return

        if not confirm_destructive(
                self,
                title="Clear Completed Tasks",
                message=f"Clear {len(completed_tasks)} completed tasks?",
                details="The tasks and their subtasks will be removed. You can undo after.",
                confirm_label="Clear Completed"
        ):
            return

        snapshot = self._tasks_snapshot([task.id for task in completed_tasks])
        for task in completed_tasks:
            self.manager.delete_task(task.id)

        if self.current_task_id and not self.manager.get_task(self.current_task_id):
            self.current_task_id = None
            self.project_view.close_inspector()

        self._reload_all()
        self._set_undo(snapshot, f'{len(completed_tasks)} completed tasks cleared')

    def create_subtask_in_current_task(self):
        if not self.current_task_id:
            QMessageBox.warning(self, 'Error', 'Please select a task first')
            return

        task = self.manager.get_task(self.current_task_id)
        if not task:
            return

        dialog = SubTaskDialog(
            self, manager=self.manager, task_id=task.id, project_id=task.project_id
        )
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_subtask_data()
        if not data['title']:
            QMessageBox.warning(self, 'Error', 'Subtask title is required')
            return

        self.manager.create_subtask(**data)
        self._reload_all()

    def toggle_subtask_status(self, subtask_id: str):
        subtask = self.manager.get_subtask(subtask_id)
        if not subtask:
            return

        subtask.toggle_complete()
        self.manager.update_subtask(subtask_id, completed=subtask.completed)
        self._reload_all()

    def edit_subtask_by_id(self, subtask_id: str):
        subtask = self.manager.get_subtask(subtask_id)
        if not subtask:
            return

        dialog = SubTaskDialog(self, subtask=subtask, manager=self.manager)
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_subtask_data()
        if not data['title']:
            QMessageBox.warning(self, 'Error', 'Subtask title is required')
            return

        self.manager.update_subtask(subtask_id, **data)
        self._reload_all()

    def delete_subtask_by_id(self, subtask_id: str):
        subtask = self.manager.get_subtask(subtask_id)
        if not subtask:
            return

        if not confirm_destructive(
                self,
                title="Delete Subtask",
                message=f'Delete subtask "{self._shorten(subtask.title, 80)}"?',
                details="You can undo immediately after.",
                confirm_label="Delete Subtask"
        ):
            return

        snapshot = self._subtask_snapshot(subtask_id)
        self.manager.delete_subtask(subtask_id)
        self._reload_all()
        self._set_undo(snapshot, f'Subtask deleted: {self._shorten(subtask.title)}')

    def clear_completed_subtasks_in_current_task(self):
        if not self.current_task_id:
            return

        subtasks = self.manager.get_subtasks_by_task(self.current_task_id)
        completed_subtasks = [subtask for subtask in subtasks if subtask.completed]
        if not completed_subtasks:
            self.status_bar.showMessage('No completed subtasks to clear', 2000)
            return

        if not confirm_destructive(
                self,
                title="Clear Completed Subtasks",
                message=f"Clear {len(completed_subtasks)} completed subtasks?",
                details="You can undo after.",
                confirm_label="Clear Completed"
        ):
            return

        snapshot = self._subtasks_snapshot([subtask.id for subtask in completed_subtasks])
        for subtask in completed_subtasks:
            self.manager.delete_subtask(subtask.id)

        self._reload_all()
        self._set_undo(snapshot, f'{len(completed_subtasks)} completed subtasks cleared')

    def create_idea(self):
        dialog = IdeaDialog(self)
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_idea_data()
        if not data['text']:
            QMessageBox.warning(self, 'Error', 'Idea text is required')
            return

        idea = self.manager.create_idea(**data)
        self.current_idea_id = idea.id
        self._reload_all()
        self.show_ideas()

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
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_idea_data()
        if not data['text']:
            QMessageBox.warning(self, 'Error', 'Idea text is required')
            return

        self.manager.update_idea(idea.id, **data)
        self._reload_all()

    def delete_idea_by_id(self, idea_id: str):
        idea = self.manager.get_idea(idea_id)
        if not idea:
            return

        if not confirm_destructive(
                self,
                title="Delete Idea",
                message=f'Delete idea "{self._shorten(idea.text, 80)}"?',
                details="You can undo immediately after.",
                confirm_label="Delete Idea"
        ):
            return

        snapshot = self._idea_snapshot(idea_id)
        self.manager.delete_idea(idea_id)
        if self.current_idea_id == idea_id:
            self.current_idea_id = None
        self._reload_all()
        self._set_undo(snapshot, f'Idea deleted: {self._shorten(idea.text)}')

    def _choose_project_id(self, title: str):
        projects = self.manager.get_all_projects()
        if not projects:
            QMessageBox.information(self, title, 'Create a project first.')
            return None

        labels = [project.name for project in projects]
        current_index = 0
        if self.current_project_id:
            for index, project in enumerate(projects):
                if project.id == self.current_project_id:
                    current_index = index
                    break

        selected, accepted = QInputDialog.getItem(
            self, title, 'Project:', labels, current_index, False
        )
        if not accepted:
            return None
        return projects[labels.index(selected)].id

    def create_task_from_idea(self, idea_id: str):
        idea = self.manager.get_idea(idea_id)
        if not idea:
            return

        project_id = self.current_project_id
        if not project_id or not self.manager.get_project(project_id):
            project_id = self._choose_project_id('Create Task from Idea')
            if not project_id:
                return

        dialog = TaskDialog(
            self,
            manager=self.manager,
            project_id=project_id,
            initial_title=idea.text,
            initial_description=idea.text
        )
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_task_data()
        if not data['title']:
            return

        task = self.manager.create_task(**data)
        self._reload_all()
        self.open_task(task.id)
        self.status_bar.showMessage('Task created from idea', 3000)

    def create_project_from_idea(self, idea_id: str):
        idea = self.manager.get_idea(idea_id)
        if not idea:
            return

        first_line = idea.text.strip().splitlines()[0] if idea.text.strip() else "Untitled Project"
        dialog = ProjectDialog(
            self,
            manager=self.manager,
            initial_name=first_line[:100],
            initial_description=idea.text
        )
        if dialog.exec_() != QDialog.Accepted:
            return

        data = dialog.get_project_data()
        if not data['name']:
            return

        project = self.manager.create_project(**data)
        self._reload_all()
        self.open_project(project.id)
        self.status_bar.showMessage('Project created from idea', 3000)

    def show_task_context_menu(self, position):
        item = self.project_view.task_list.itemAt(position)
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

        menu.exec_(self.project_view.task_list.viewport().mapToGlobal(position))

    def show_subtask_context_menu(self, position):
        item = self.project_view.inspector.subtask_list.itemAt(position)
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

        menu.exec_(
            self.project_view.inspector.subtask_list.viewport().mapToGlobal(position)
        )

    def show_idea_context_menu(self, position):
        item = self.ideas_view.idea_list.itemAt(position)
        menu = QMenu()

        if item:
            idea_id = item.data(Qt.UserRole)
            if idea_id:
                edit_action = QAction("Edit Idea", self)
                edit_action.triggered.connect(lambda: self.edit_idea_by_id(idea_id))
                menu.addAction(edit_action)

                task_action = QAction("Create Task from Idea...", self)
                task_action.triggered.connect(lambda: self.create_task_from_idea(idea_id))
                menu.addAction(task_action)

                project_action = QAction("Create Project from Idea...", self)
                project_action.triggered.connect(lambda: self.create_project_from_idea(idea_id))
                menu.addAction(project_action)

                menu.addSeparator()

                delete_action = QAction("Delete Idea", self)
                delete_action.triggered.connect(lambda: self.delete_idea_by_id(idea_id))
                menu.addAction(delete_action)

                menu.addSeparator()

        new_action = QAction("New Idea", self)
        new_action.triggered.connect(self.create_idea)
        menu.addAction(new_action)

        menu.exec_(self.ideas_view.idea_list.viewport().mapToGlobal(position))

    def _shorten(self, text: str, limit: int = 48) -> str:
        if not text:
            return ""
        text = " ".join(text.split())
        if len(text) <= limit:
            return text
        return text[:limit - 3] + "..."

    def _empty_snapshot(self):
        return {'projects': [], 'tasks': [], 'subtasks': [], 'ideas': []}

    def _merge_snapshot(self, target, part):
        for key in ('projects', 'tasks', 'subtasks', 'ideas'):
            target[key].extend(part.get(key, []))
        return target

    def _project_snapshot(self, project_id):
        snapshot = self._empty_snapshot()
        project = self.manager.get_project(project_id)
        if not project:
            return snapshot

        snapshot['projects'].append(project.to_dict())
        for task in self.manager.get_tasks_by_project(project_id):
            snapshot['tasks'].append(task.to_dict())
            for subtask in self.manager.get_subtasks_by_task(task.id):
                snapshot['subtasks'].append(subtask.to_dict())
        return snapshot

    def _task_snapshot(self, task_id):
        snapshot = self._empty_snapshot()
        task = self.manager.get_task(task_id)
        if not task:
            return snapshot

        snapshot['tasks'].append(task.to_dict())
        for subtask in self.manager.get_subtasks_by_task(task_id):
            snapshot['subtasks'].append(subtask.to_dict())
        return snapshot

    def _tasks_snapshot(self, task_ids):
        snapshot = self._empty_snapshot()
        for task_id in task_ids:
            self._merge_snapshot(snapshot, self._task_snapshot(task_id))
        return snapshot

    def _subtask_snapshot(self, subtask_id):
        snapshot = self._empty_snapshot()
        subtask = self.manager.get_subtask(subtask_id)
        if subtask:
            snapshot['subtasks'].append(subtask.to_dict())
        return snapshot

    def _subtasks_snapshot(self, subtask_ids):
        snapshot = self._empty_snapshot()
        for subtask_id in subtask_ids:
            self._merge_snapshot(snapshot, self._subtask_snapshot(subtask_id))
        return snapshot

    def _idea_snapshot(self, idea_id):
        snapshot = self._empty_snapshot()
        idea = self.manager.get_idea(idea_id)
        if idea:
            snapshot['ideas'].append(idea.to_dict())
        return snapshot

    def _set_undo(self, snapshot, message: str):
        self._undo_snapshot = snapshot
        self.undo_toast.show_message(message)

    def undo_last_action(self):
        if not self._undo_snapshot:
            self.status_bar.showMessage('Nothing to undo', 2000)
            return

        self.undo_toast.hide()
        snapshot = self._undo_snapshot
        self._undo_snapshot = None

        if not self.manager.restore_snapshot(snapshot):
            self.status_bar.showMessage('Nothing to restore', 2000)
            return

        self._reload_all()

        if snapshot.get('projects'):
            self.open_project(snapshot['projects'][0]['id'])
        elif snapshot.get('tasks'):
            task_data = snapshot['tasks'][0]
            self.open_project(task_data['project_id'])
            self.open_task(task_data['id'])
        elif snapshot.get('subtasks'):
            subtask_data = snapshot['subtasks'][0]
            task = self.manager.get_task(subtask_data['task_id'])
            if task:
                self.open_project(task.project_id)
                self.open_task(task.id)
        elif snapshot.get('ideas'):
            self.current_idea_id = snapshot['ideas'][0]['id']
            self.show_ideas()

        self.status_bar.showMessage('Restored', 3000)

    def _build_palette_items(self):
        items = [
            {"key": "action:overview", "title": "Overview", "detail": "Show the project overview", "group": "Navigation"},
            {"key": "action:ideas", "title": "Ideas", "detail": "Open the ideas inbox", "group": "Navigation"},
            {"key": "action:current_project", "title": "Current Project", "detail": "Open the current or first project", "group": "Navigation"},
            {"key": "action:new_project", "title": "New Project", "detail": "Create a project", "group": "Action"},
            {"key": "action:new_task", "title": "New Task", "detail": "Create a task in the current project", "group": "Action"},
            {"key": "action:new_subtask", "title": "New Subtask", "detail": "Create a subtask in the current task", "group": "Action"},
            {"key": "action:new_idea", "title": "New Idea", "detail": "Capture an idea", "group": "Action"},
            {"key": "action:focus", "title": "Toggle Focus Mode", "detail": "Hide or show the navigation column", "group": "Action"},
            {"key": "action:stats", "title": "Toggle Statistics", "detail": "Show or hide the global statistics bar", "group": "Action"},
            {"key": "action:export_json", "title": "Export Data", "detail": "Save all data to a JSON file", "group": "Action"},
            {"key": "action:import_json", "title": "Import Data", "detail": "Replace all data from a JSON file", "group": "Action"},
            {"key": "action:export_markdown", "title": "Export Project to Markdown", "detail": "Save the current project as Markdown", "group": "Action"},
            {"key": "action:refresh", "title": "Refresh", "detail": "Reload data from disk", "group": "Action"},
            {"key": "action:shortcuts", "title": "Keyboard Shortcuts", "detail": "Show all shortcuts", "group": "Action"},
            {"key": "action:help", "title": "Help", "detail": "Open the help dialog", "group": "Action"},
            {"key": "action:about", "title": "About", "detail": "About Smart Project Manager", "group": "Action"},
        ]

        for project in self.manager.get_all_projects():
            tasks = self.manager.get_tasks_by_project(project.id)
            active = sum(1 for task in tasks if not task.completed)
            items.append({
                "key": f"project:{project.id}",
                "title": project.name,
                "detail": f"{active} active | {len(tasks)} tasks",
                "group": "Project"
            })

        for task in self.manager.tasks.values():
            project = self.manager.get_project(task.project_id)
            due = f" | due {task.due_date}" if task.due_date else ""
            state = " | completed" if task.completed else ""
            items.append({
                "key": f"task:{task.id}",
                "title": task.title,
                "detail": f"{project.name if project else 'Unknown project'}{state}{due}",
                "group": "Task"
            })

        for subtask in self.manager.subtasks.values():
            task = self.manager.get_task(subtask.task_id)
            items.append({
                "key": f"subtask:{subtask.id}",
                "title": subtask.title,
                "detail": task.title if task else "Unknown task",
                "group": "Subtask"
            })

        for idea in self.manager.get_all_ideas():
            items.append({
                "key": f"idea:{idea.id}",
                "title": idea.text,
                "detail": "Captured idea",
                "group": "Idea"
            })

        return items

    def show_command_palette(self):
        dialog = CommandPalette(self, self._build_palette_items())
        if dialog.exec_() == QDialog.Accepted and dialog.selected_key:
            self._dispatch_palette_key(dialog.selected_key)

    def _dispatch_palette_key(self, key: str):
        if key.startswith("project:"):
            self.open_project(key.split(":", 1)[1])
            return

        if key.startswith("task:"):
            self.open_task(key.split(":", 1)[1])
            return

        if key.startswith("subtask:"):
            subtask = self.manager.get_subtask(key.split(":", 1)[1])
            if subtask:
                self.open_task(subtask.task_id)
                self.project_view.inspector.subtask_list.set_current_id(subtask.id)
            return

        if key.startswith("idea:"):
            self.current_idea_id = key.split(":", 1)[1]
            self.show_ideas()
            self.ideas_view.idea_list.set_current_id(self.current_idea_id)
            return

        actions = {
            "action:overview": self.show_overview,
            "action:ideas": self.show_ideas,
            "action:current_project": self.show_current_project,
            "action:new_project": self.create_project,
            "action:new_task": self.create_task_in_current_project,
            "action:new_subtask": self.create_subtask_in_current_task,
            "action:new_idea": self.create_idea,
            "action:focus": self.toggle_focus_mode,
            "action:stats": self.toggle_statistics,
            "action:export_json": self.export_data,
            "action:import_json": self.import_data,
            "action:export_markdown": self.export_project_to_markdown,
            "action:refresh": self.refresh_view,
            "action:shortcuts": self.show_shortcuts,
            "action:help": self.show_help,
            "action:about": self.show_about,
        }
        action = actions.get(key)
        if action:
            action()

    def _setting_bool(self, key: str, default: bool = False) -> bool:
        value = self.settings.value(key, default)
        if isinstance(value, bool):
            return value
        return str(value).lower() in ("1", "true", "yes")

    def _restore_layout(self):
        geometry = self.settings.value("window_geometry")
        if geometry:
            self.restoreGeometry(geometry)

        state = self.settings.value("shell_splitter")
        if state:
            self.shell_splitter.restoreState(state)
        self.shell_splitter.setHandleWidth(2)

        state = self.settings.value("project_splitter")
        if state:
            self.project_view.content_splitter.restoreState(state)

        task_filter = self.settings.value("task_filter", "all")
        if task_filter in ("all", "active", "done", "overdue"):
            self._task_filter = task_filter

        subtask_filter = self.settings.value("subtask_filter", "all")
        if subtask_filter in ("all", "active", "done"):
            self._subtask_filter = subtask_filter

        self._apply_focus_mode(self._setting_bool("focus_mode", False))
        self._apply_stats_visibility(self._setting_bool("stats_visible", True))

    def _restore_selection_state(self):
        project_id = self.settings.value("current_project_id")
        if project_id and self.manager.get_project(project_id):
            self.current_project_id = project_id

        task_id = self.settings.value("current_task_id")
        if task_id and self.manager.get_task(task_id):
            self.current_task_id = task_id

        idea_id = self.settings.value("current_idea_id")
        if idea_id and self.manager.get_idea(idea_id):
            self.current_idea_id = idea_id

    def _save_layout(self):
        self.settings.setValue("window_geometry", self.saveGeometry())
        self.settings.setValue("shell_splitter", self.shell_splitter.saveState())
        self.settings.setValue(
            "project_splitter", self.project_view.content_splitter.saveState()
        )
        self.settings.setValue("focus_mode", self._focus_mode)
        self.settings.setValue("stats_visible", self.stats_bar.isVisible())
        self.settings.setValue("task_filter", self._task_filter)
        self.settings.setValue("subtask_filter", self._subtask_filter)
        self.settings.setValue("current_project_id", self.current_project_id or "")
        self.settings.setValue("current_task_id", self.current_task_id or "")
        self.settings.setValue("current_idea_id", self.current_idea_id or "")

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, 'undo_toast') and self.undo_toast.isVisible():
            self.undo_toast.reposition()

    def refresh_view(self):
        self.manager.load_data()
        self._reload_all()
        self.status_bar.showMessage('View refreshed', 3000)

    def update_statistics(self):
        stats = self.manager.get_statistics()
        self.stats_bar.update_stats(stats)

    def toggle_statistics(self):
        visible = not self.stats_bar.isVisible()
        self.stats_bar.setVisible(visible)
        self.settings.setValue("stats_visible", visible)

    def _apply_stats_visibility(self, visible: bool):
        self.stats_bar.setVisible(visible)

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
            self._reload_all()
            self.show_overview()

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
        self._save_layout()
        event.accept()
