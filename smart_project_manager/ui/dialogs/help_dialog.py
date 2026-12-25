# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QWidget, QFrame
)
from PyQt5.QtCore import Qt


class HelpDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Help - Smart Project Manager")
        self.setMinimumWidth(720)
        self.setMinimumHeight(680)
        self.setModal(True)

        self.setup_ui()
        self.center_dialog()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        header = QFrame()
        header.setStyleSheet("QFrame { background-color: #1e2026; }")
        header.setFixedHeight(70)

        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(20, 15, 20, 15)

        title_label = QLabel("Help")
        title_label.setStyleSheet(
            "QLabel { color: #007acc; font-size: 20px; font-weight: bold; }"
        )
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)

        layout.addWidget(header)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.NoFrame)
        scroll_area.setStyleSheet("QScrollArea { background-color: #181a1e; border: none; }")

        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #181a1e;")
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(24, 20, 24, 20)
        content_layout.setSpacing(14)

        content_layout.addWidget(self._make_section(
            "WORKSPACE LAYOUT",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>The window has a navigation column on the left and a workspace on the right</li>
            <li>Left column: <b>PROJECTS</b> on top, <b>IDEAS</b> below, separated by a draggable splitter</li>
            <li>The workspace starts with a breadcrumb bar: <b>Projects &gt; Project &gt; Task</b>. Click any segment to navigate</li>
            <li>Below the breadcrumb: a compact project summary card with a <b>Details</b> toggle</li>
            <li>The <b>TASKS</b> list sits on the left of the workspace and the selected task with its <b>SUBTASKS</b> on the right</li>
            <li>All splitter handles are draggable. Panes never collapse completely</li>
            <li><b>Focus mode</b> (<code>Ctrl+B</code>) hides the navigation column so the workspace uses the full width</li>
            <li>Panel headers show live counters, for example <b>TASKS (5)</b></li>
            <li>The global statistics panel is in the status bar at the bottom</li>
            <li>Window geometry, splitter sizes, filters and the last selection are restored on the next launch</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "FIRST STEPS",
            """<ol style='color: #ddd; margin: 0; padding-left: 20px;'>
            <li>Click <b>+ Add</b> in the <b>PROJECTS</b> pane or use <b>File -&gt; New Project</b> (<code>Ctrl+N</code>).</li>
            <li>Select the new project. The project summary and the <b>TASKS</b> list update automatically.</li>
            <li>Type a task title in the field at the bottom of the <b>TASKS</b> pane and press <code>Enter</code>. For description, priority or due date, use <b>+ Add</b> or <code>Ctrl+T</code>.</li>
            <li>Select the task. The task header and the <b>SUBTASKS</b> list update automatically.</li>
            <li>Type a subtask title in the field at the bottom of the <b>SUBTASKS</b> pane and press <code>Enter</code>. Use <b>+ Add</b> or <code>Ctrl+Shift+T</code> to set priority.</li>
            <li>Capture an idea by typing in the field at the bottom of the <b>IDEAS</b> pane and pressing <code>Enter</code>.</li>
            <li>Press <code>Ctrl+K</code> at any time to search everything or run a command.</li>
            </ol>"""
        ))

        content_layout.addWidget(self._make_section(
            "SEARCH, FILTERS AND COMMAND PALETTE",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Each pane has its own search box: <b>Search projects...</b>, <b>Search tasks...</b>, <b>Search subtasks...</b>, <b>Search ideas...</b></li>
            <li>Search is case-insensitive and matches substrings</li>
            <li>Projects filter by name and description, tasks by title and description, subtasks by title, ideas by text</li>
            <li>The <b>TASKS</b> pane has filter chips: <b>All</b>, <b>Active</b>, <b>Done</b>, <b>Overdue</b>, each with a live count</li>
            <li>The <b>SUBTASKS</b> pane has filter chips: <b>All</b>, <b>Active</b>, <b>Done</b>, each with a live count</li>
            <li>Search and filters work together. Panel counters always show the total count, not the filtered count</li>
            <li><b>Command palette</b> (<code>Ctrl+K</code>): search across projects, tasks, subtasks and ideas, or run actions such as New Task, Export and Focus Mode</li>
            <li><b>Global search</b> (<code>Ctrl+F</code>) opens the same palette for a quick jump to any object</li>
            <li>Selection is preserved across CRUD operations, even if the current project or task is temporarily filtered out</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "SORTING",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Projects are ordered by creation time, oldest first</li>
            <li>Tasks inside a project are ordered by creation time, oldest first</li>
            <li>Subtasks inside a task are ordered by creation time, oldest first</li>
            <li>Manual ordering is not supported at the moment</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "PROJECTS",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Name up to 100 characters, description up to 2000 characters, author up to 50 characters, all with live counters in the dialog.</li>
            <li>Author and link are optional and can be set during creation and edited later.</li>
            <li>The link is validated: a scheme such as <code>https://</code> is required.</li>
            <li>The project card shows the name, status badge, overall progress, task and subtask counters. <b>Details</b> reveals author, link, creation date, update date and description.</li>
            <li>Full CRUD: right-click in the list, <b>Edit -&gt; Edit Project</b> (<code>Ctrl+E</code>), <b>Edit -&gt; Delete Project</b> (<code>Ctrl+D</code>), or the <b>Edit</b> / <b>Delete</b> buttons on the card.</li>
            <li>Right-click a project and choose <b>Export to Markdown...</b> to save the project as a Markdown document with its author, tasks and subtasks.</li>
            <li>Deleting a project is recoverable: use <b>Undo</b> in the toast or <code>Ctrl+Z</code>.</li>
            <li>When no project is selected, the card shows a placeholder, so the pane never looks empty.</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "TASKS",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Title up to 100 characters, description up to 2000 characters, both with live counters in the dialog.</li>
            <li>Each row shows a completion checkbox, the title, the priority, subtask progress (<b>done/total</b> with a mini bar) and the due date.</li>
            <li><b>Overdue Nd</b> is shown in red when the due date has passed and the task is not completed.</li>
            <li><b>Quick add:</b> type a title in the field at the bottom of the pane and press <code>Enter</code>. The task is created with low priority and no due date.</li>
            <li>Double-click a row, or press <code>Enter</code>, to edit. Press <code>Space</code> to toggle completion, <code>Delete</code> to remove.</li>
            <li>Each row has a <b>...</b> menu with <b>Edit Task</b> and <b>Delete Task</b>.</li>
            <li>Task completion is manual: use the checkbox, the task header, or <code>Space</code>. Subtask completion does not auto-complete the parent.</li>
            <li><b>Clear Completed</b> is in the <b>...</b> menu of the <b>TASKS</b> header. It is undoable.</li>
            <li>Full CRUD: right-click in the list, <b>Edit -&gt; Edit Task</b> (<code>Ctrl+Shift+E</code>), <b>Edit -&gt; Delete Task</b> (<code>Ctrl+Shift+D</code>), or the buttons in the task header.</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "SUBTASKS",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Subtasks are simplified: title and priority only.</li>
            <li>Title up to 100 characters, with a live counter in the dialog.</li>
            <li>Toggle completion with the checkbox on the row, or press <code>Space</code> on the selected row.</li>
            <li><b>Quick add:</b> type a title in the field at the bottom of the <b>SUBTASKS</b> pane and press <code>Enter</code>.</li>
            <li>Double-click a row, or press <code>Enter</code>, to edit. Press <code>Delete</code> to remove.</li>
            <li><b>Clear Completed</b> is in the <b>...</b> menu of the <b>SUBTASKS</b> header. It is undoable.</li>
            <li>Subtask completion does not change the parent task status. The task must be completed manually.</li>
            <li>Full CRUD: right-click in the list, the row <b>...</b> menu, or <b>+ Add</b> in the pane header.</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "IDEAS",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Ideas are short standalone notes for the future: plain text plus a creation date. They are neither tasks nor subtasks.</li>
            <li>The <b>IDEAS</b> pane sits under <b>PROJECTS</b>; drag the splitter handle to resize both.</li>
            <li>Text up to 500 characters with a live counter in the dialog. Newest ideas are listed first.</li>
            <li><b>Quick capture:</b> type in the field at the bottom of the pane and press <code>Enter</code>.</li>
            <li>Double-click a row to edit. Press <code>Delete</code> to remove.</li>
            <li>Each row has a <b>...</b> menu with <b>Edit Idea</b>, <b>Create Task from Idea</b>, <b>Create Project from Idea</b> and <b>Delete Idea</b>.</li>
            <li>Full CRUD also via the context menu, <b>+ Add</b>, and <b>File -&gt; New Idea</b> (<code>Ctrl+Shift+I</code>).</li>
            <li>The pane header shows the total count, for example <b>IDEAS (4)</b>, and the status bar shows the global idea counter.</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "UNDO AND LAYOUT PERSISTENCE",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Deleting a project, task, subtask or idea shows a toast with an <b>Undo</b> button</li>
            <li>The same action is available from <b>Edit -&gt; Undo Last Delete or Clear</b> (<code>Ctrl+Z</code>)</li>
            <li>Clearing completed tasks or subtasks is also undoable as a single step</li>
            <li>Only the most recent destructive action is kept in the undo buffer</li>
            <li>The window geometry, splitter sizes, focus mode, project details state, filters and the last selected project, task and idea are restored on the next launch</li>
            <li>UI state is stored separately from project data and survives restarts</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "STABLE SELECTION",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li>Selection in the project, task, subtask and idea lists is preserved across every CRUD operation.</li>
            <li>Select a project, select a task, create a subtask - project and task selection stay in place.</li>
            <li>Switch to another project and come back - the previously selected task is restored.</li>
            <li>Programmatic selection updates never emit change signals, and a single reload path restores everything consistently.</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "EXPORT AND IMPORT",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li><b>File -> Export</b> (<code>Ctrl+Shift+S</code>) - writes the whole dataset to a single JSON file.</li>
            <li><b>File -> Import</b> (<code>Ctrl+I</code>) - replaces the current dataset with a JSON file. <b>This overwrites all existing data.</b> A temporary backup of the current file is created automatically before import and removed on success.</li>
            <li><b>File -> Export Project to Markdown...</b> (<code>Ctrl+Shift+M</code>) - saves the currently selected project as a Markdown document. The document includes the project name, author, description, link, dates, progress, status, all tasks with their fields, and all subtasks. Use it for reports, documentation, or printing.</li>
            <li>Use Export before Import to keep a copy of your current data if you want to be extra safe.</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "DESKTOP INTEGRATION (LINUX)",
            """<ul style='color: #ddd; margin: 0; padding-left: 18px;'>
            <li><b>File -> Create Desktop Entry</b> - creates a launcher in the application menu and/or on the desktop.</li>
            <li>Choose the application menu (<code>~/.local/share/applications/</code>) and/or the desktop (<code>~/Desktop/</code>).</li>
            <li>After creation you may need to log out and back in for the menu entry to appear.</li>
            <li>The desktop launcher may show "Unsecured Application Launcher" on first launch. Right-click -> <b>Allow Launching</b> (one-time).</li>
            </ul>"""
        ))

        content_layout.addWidget(self._make_section(
            "KEYBOARD SHORTCUTS",
            """<table style='color: #ddd; font-size: 12px; border-collapse: collapse;'>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+K</code></td><td>Command palette / global search</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+F</code></td><td>Global search</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+B</code></td><td>Toggle focus mode</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Z</code></td><td>Undo the last delete or clear</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+N</code></td><td>New project</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+T</code></td><td>New task in the current project</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Shift+T</code></td><td>New subtask in the current task</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Shift+I</code></td><td>New idea</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Alt+E</code></td><td>Edit selected idea</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Alt+R</code></td><td>Delete selected idea</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+E</code></td><td>Edit current project</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+D</code></td><td>Delete current project</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Shift+E</code></td><td>Edit current task</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Shift+D</code></td><td>Delete current task</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+I</code></td><td>Import</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Shift+S</code></td><td>Export JSON</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Shift+M</code></td><td>Export current project to Markdown</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>F5</code></td><td>Refresh view</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>F1</code></td><td>Open help</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+/</code></td><td>Show keyboard shortcuts</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+A</code></td><td>Open about</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Ctrl+Q</code></td><td>Exit application</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Enter</code></td><td>Edit selected task, subtask or idea</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Space</code></td><td>Toggle selected task or subtask</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Delete</code></td><td>Delete selected task, subtask or idea</td></tr>
            <tr><td style='padding: 3px 16px 3px 0;'><code>Enter</code></td><td>Submit a quick-add field (tasks, subtasks, ideas)</td></tr>
            </table>"""
        ))

        content_layout.addWidget(self._make_section(
            "DATA LOCATION",
            """<p style='color: #ddd; margin: 0;'>
            All project data is stored locally:
            </p>
            <ul style='color: #ddd; margin: 6px 0 0 0; padding-left: 18px;'>
            <li>Projects, tasks, subtasks, ideas: <code>~/.smart_project_manager/projects.json</code></li>
            <li>Window layout, filters, focus mode and last selection: Qt settings storage, separate from the data file (on Linux: <code>~/.config/SmartLegionLab/Smart Project Manager.conf</code>)</li>
            </ul>
            <p style='color: #ddd; margin: 8px 0 0 0;'>
            The uninstaller never touches your data. To remove it manually: <code>rm -rf ~/.smart_project_manager</code>
            </p>"""
        ))

        content_layout.addStretch()

        scroll_area.setWidget(content_widget)
        layout.addWidget(scroll_area)

        button_panel = QFrame()
        button_panel.setStyleSheet("QFrame { background-color: #1e2026; }")
        button_panel.setFixedHeight(60)

        button_layout = QHBoxLayout(button_panel)
        button_layout.setContentsMargins(20, 12, 20, 12)
        button_layout.addStretch()

        ok_button = QPushButton("Close")
        ok_button.setFixedSize(110, 36)
        ok_button.setCursor(Qt.PointingHandCursor)
        ok_button.setStyleSheet(
            "QPushButton { background-color: #007acc; color: white; font-weight: bold; "
            "border: none; border-radius: 5px; padding: 8px 16px; }"
            "QPushButton:hover { background-color: #0066b3; }"
            "QPushButton:pressed { background-color: #005a99; }"
        )
        ok_button.clicked.connect(self.accept)
        button_layout.addWidget(ok_button)

        layout.addWidget(button_panel)

    def _make_section(self, title, html_content):
        frame = QFrame()
        frame.setStyleSheet("QFrame { background-color: transparent; }")
        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(0, 0, 0, 0)
        frame_layout.setSpacing(6)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            "QLabel { color: #007acc; font-size: 11px; font-weight: bold; letter-spacing: 1px; }"
        )
        frame_layout.addWidget(title_label)

        content_label = QLabel(html_content)
        content_label.setTextFormat(Qt.RichText)
        content_label.setWordWrap(True)
        content_label.setOpenExternalLinks(True)
        content_label.setTextInteractionFlags(Qt.TextBrowserInteraction)
        content_label.setStyleSheet(
            "QLabel { color: #ddd; font-size: 12px; }"
            "code { font-family: Consolas, monospace; background-color: #23262d; "
            "padding: 2px 6px; border-radius: 3px; color: #2ecc71; }"
            "a:hover { text-decoration: underline; }"
        )
        frame_layout.addWidget(content_label)

        return frame

    def center_dialog(self):
        if self.parent():
            x = self.parent().x() + (self.parent().width() - self.width()) // 2
            y = self.parent().y() + (self.parent().height() - self.height()) // 2
            self.move(x, y)
