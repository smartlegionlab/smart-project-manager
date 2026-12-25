# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QPushButton, QFrame, QVBoxLayout
)

from smart_project_manager.ui import theme
from smart_project_manager.ui.dialogs.info_view import InfoView


class ShortcutsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Keyboard Shortcuts - Smart Project Manager")
        self.setMinimumWidth(600)
        self.setMinimumHeight(620)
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
        header.setFixedHeight(70)

        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(20, 15, 20, 15)

        title_label = QLabel("Keyboard Shortcuts")
        title_label.setStyleSheet(
            f"QLabel {{ color: {theme.ACCENT}; font-size: 20px; font-weight: bold; }}"
        )
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)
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
        sections = [
            ("NAVIGATION", [
                ("Ctrl+1", "Show Overview"),
                ("Ctrl+2", "Open the current or first project"),
                ("Ctrl+3", "Open Ideas"),
                ("Ctrl+K", "Command palette and global search"),
                ("Ctrl+F", "Global search"),
                ("Ctrl+B", "Toggle focus mode"),
                ("Ctrl+Shift+H", "Toggle the statistics panel"),
                ("Esc", "Close the task inspector"),
                ("Ctrl+Z", "Undo the last delete or clear"),
            ]),
            ("PROJECTS", [
                ("Ctrl+N", "New project"),
                ("Ctrl+E", "Edit current project"),
                ("Ctrl+D", "Delete current project (confirmation)"),
            ]),
            ("TASKS", [
                ("Ctrl+T", "New task in current project"),
                ("Ctrl+Shift+E", "Edit current task"),
                ("Ctrl+Shift+D", "Delete current task (confirmation)"),
            ]),
            ("SUBTASKS", [
                ("Ctrl+Shift+T", "New subtask in current task"),
            ]),
            ("IDEAS", [
                ("Ctrl+Shift+I", "New idea"),
                ("Ctrl+Alt+E", "Edit selected idea"),
                ("Ctrl+Alt+R", "Delete selected idea (confirmation)"),
            ]),
            ("LISTS AND QUICK ADD", [
                ("Enter", "Open the inspector or edit the selected item"),
                ("Enter", "Submit a quick-add field"),
                ("Space", "Toggle selected task or subtask"),
                ("Delete", "Delete selected item (confirmation)"),
            ]),
            ("DATA", [
                ("Ctrl+I", "Import data (confirmation)"),
                ("Ctrl+Shift+S", "Export data as JSON"),
                ("Ctrl+Shift+M", "Export current project to Markdown"),
            ]),
            ("VIEW", [
                ("F5", "Refresh view"),
                ("Ctrl+/", "Show this dialog"),
            ]),
            ("HELP", [
                ("F1", "Open help"),
                ("Ctrl+A", "Open about"),
            ]),
            ("APPLICATION", [
                ("Ctrl+Q", "Exit application"),
            ]),
        ]

        html = []
        for title, items in sections:
            html.append(f"<h3>{title}</h3>")
            html.append("<table style='border-collapse: collapse;'>")
            for key, description in items:
                html.append(
                    f"<tr><td style='padding: 3px 18px 3px 0;'>"
                    f"<code>{key}</code></td><td>{description}</td></tr>"
                )
            html.append("</table>")
        return "".join(html)

    def center_dialog(self):
        if self.parent():
            x = self.parent().x() + (self.parent().width() - self.width()) // 2
            y = self.parent().y() + (self.parent().height() - self.height()) // 2
            self.move(x, y)
