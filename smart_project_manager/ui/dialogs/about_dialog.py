# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QPushButton, QFrame, QVBoxLayout
)

from smart_project_manager import __version__ as ver
from smart_project_manager.ui import theme
from smart_project_manager.ui.dialogs.info_view import InfoView


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About Smart Project Manager")
        self.setMinimumWidth(620)
        self.setMinimumHeight(560)
        self.setModal(True)
        self.setStyleSheet(f"QDialog {{ background-color: {theme.BACKGROUND}; }}")

        self.setup_ui()
        self.center_dialog()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        header = QFrame()
        header.setStyleSheet(f"QFrame {{ background-color: {theme.SURFACE_RAISED}; }}")
        header.setFixedHeight(110)

        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(20, 20, 20, 20)
        header_layout.setSpacing(4)

        title_label = QLabel("Smart Project Manager")
        title_label.setStyleSheet(
            f"QLabel {{ color: {theme.ACCENT}; font-size: 24px; font-weight: bold; }}"
        )
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)

        version_label = QLabel(f"Version {ver}")
        version_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 12px; }}"
        )
        version_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(version_label)

        subtitle_label = QLabel("Project and task management for developers and researchers")
        subtitle_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_SECONDARY}; font-size: 11px; font-style: italic; }}"
        )
        subtitle_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(subtitle_label)

        layout.addWidget(header)

        self.view = InfoView(self)
        self.view.set_document_html(self._build_html())
        layout.addWidget(self.view, 1)

        button_panel = QFrame()
        button_panel.setStyleSheet(f"QFrame {{ background-color: {theme.SURFACE_RAISED}; }}")
        button_panel.setFixedHeight(60)

        button_layout = QHBoxLayout(button_panel)
        button_layout.setContentsMargins(20, 12, 20, 12)
        button_layout.addStretch()

        ok_button = QPushButton("Close")
        ok_button.setFixedSize(110, 36)
        ok_button.setCursor(Qt.PointingHandCursor)
        ok_button.setStyleSheet(theme.flat_button_style("accent"))
        ok_button.clicked.connect(self.accept)
        button_layout.addWidget(ok_button)
        layout.addWidget(button_panel)

    def _build_html(self) -> str:
        return f"""
        <h3>WORKSPACE</h3>
        <ul>
        <li>Navigation sidebar: Overview, Ideas and the project list</li>
        <li>Overview is the start screen with project cards, progress and overdue counts</li>
        <li>Project screen with a full-width task list and filters</li>
        <li>Task inspector opens on demand and contains subtasks</li>
        <li>Breadcrumbs: Overview &gt; Project &gt; Task</li>
        <li>Focus mode hides the navigation column</li>
        <li>Global statistics panel in the status bar; Ctrl+Shift+H toggles it</li>
        <li>Window layout, filters and context are restored on launch; the start screen is Overview</li>
        </ul>

        <h3>CORE FEATURES</h3>
        <ul>
        <li>Projects with name, description, optional author, optional link</li>
        <li>Tasks with priority and due date; simplified subtasks with title and priority</li>
        <li>Quick add for tasks, subtasks and ideas via Enter</li>
        <li>Task filters: All, Active, Done, Overdue; subtask filters: All, Active, Done</li>
        <li>Completion checkboxes on task and subtask rows</li>
        <li>Command palette and global search (Ctrl+K, Ctrl+F)</li>
        <li>Confirmation dialogs for every destructive action; project deletion requires typing its name</li>
        <li>Undo for deletes and clear-completed actions (Ctrl+Z)</li>
        <li>Convert ideas into tasks or projects</li>
        <li>JSON export and import; Markdown export for a single project</li>
        <li>Dark theme optimized for extended use</li>
        </ul>

        <h3>DATA AND PRIVACY</h3>
        <p>
        All data stays on your machine. No cloud, no telemetry, no network access at runtime.
        Your projects are stored in <code>~/.smart_project_manager/projects.json</code>.
        </p>

        <h3>LINKS</h3>
        <ul>
        <li><a href="https://github.com/smartlegionlab/smart-project-manager">GitHub Repository</a></li>
        <li><a href="https://github.com/smartlegionlab/smart-project-manager/releases">Releases</a></li>
        <li><a href="https://github.com/smartlegionlab/smart-project-manager/blob/master/LICENSE">License (BSD 3-Clause)</a></li>
        <li><a href="https://github.com/smartlegionlab/smart-project-manager/blob/master/DISCLAIMER.md">Disclaimer</a></li>
        <li><a href="https://smartlegionlab.github.io/">Smart Legion Lab</a></li>
        </ul>

        <p style="color: {theme.TEXT_FAINT}; font-size: 10px; text-align: center;">
        Copyright (c) 2026, Alexander Suvorov. All rights reserved.
        </p>
        """

    def center_dialog(self):
        if self.parent():
            x = self.parent().x() + (self.parent().width() - self.width()) // 2
            y = self.parent().y() + (self.parent().height() - self.height()) // 2
            self.move(x, y)
