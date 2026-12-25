# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QPushButton, QFrame, QVBoxLayout
)

from smart_project_manager.ui import theme
from smart_project_manager.ui.dialogs.info_view import InfoView


class HelpDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Help - Smart Project Manager")
        self.setMinimumWidth(720)
        self.setMinimumHeight(680)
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

        title_label = QLabel("Help")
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
            ("WORKSPACE LAYOUT", """
            <ul>
            <li>The window has a navigation sidebar on the left and a single workspace on the right</li>
            <li>Sidebar sections: <b>Overview</b>, <b>Ideas</b> and the project list</li>
            <li><b>Overview</b> is the start screen: project cards with progress, active tasks, overdue count and an <b>Open</b> action</li>
            <li>Opening a project replaces the workspace with the project screen and the full task list</li>
            <li>The task inspector opens on the right only when a task is selected</li>
            <li><b>Ideas</b> is a separate workspace opened from the sidebar, not a permanent pane</li>
            <li>Breadcrumbs show <b>Overview &gt; Project &gt; Task</b>. <b>Back</b> closes the inspector first, then returns to Overview</li>
            <li><b>Focus mode</b> (<code>Ctrl+B</code>) hides the sidebar so the workspace uses the full width</li>
            <li><code>Ctrl+1</code>, <code>Ctrl+2</code> and <code>Ctrl+3</code> switch between Overview, the current project and Ideas</li>
            <li>The global statistics panel is in the status bar at the bottom; <code>Ctrl+Shift+H</code> toggles it</li>
            <li>Window geometry, sidebar width, inspector width and filters are restored on the next launch; the start screen is always Overview</li>
            </ul>
            """),
            ("FIRST STEPS", """
            <ol>
            <li>Launch the app. It opens on <b>Overview</b>.</li>
            <li>Click <b>+ Add Project</b> on Overview or use <b>File -&gt; New Project</b> (<code>Ctrl+N</code>).</li>
            <li>Open the project from the sidebar or from its Overview card.</li>
            <li>Type a task title in the field at the bottom of the task list and press <code>Enter</code>.</li>
            <li>Click the task to open the inspector. Add subtasks in the field at the bottom of the inspector.</li>
            <li>Click <b>Ideas</b> in the sidebar to capture an idea. Type in the quick-add field and press <code>Enter</code>.</li>
            <li>Press <code>Ctrl+K</code> at any time to search everything or run a command.</li>
            </ol>
            """),
            ("SEARCH, FILTERS AND COMMAND PALETTE", """
            <ul>
            <li>The task list has a search box that filters tasks of the current project by title and description</li>
            <li>The task inspector has a search box that filters subtasks by title</li>
            <li>The <b>Ideas</b> workspace has a search box that filters ideas by text</li>
            <li>Search is case-insensitive and matches substrings</li>
            <li>The task list has filter chips: <b>All</b>, <b>Active</b>, <b>Done</b>, <b>Overdue</b>, each with a live count</li>
            <li>The inspector has subtask filter chips: <b>All</b>, <b>Active</b>, <b>Done</b>, each with a live count</li>
            <li>Search and filters work together. Section labels always show the total count, not the filtered count</li>
            <li><b>Command palette</b> (<code>Ctrl+K</code>): search across projects, tasks, subtasks and ideas, or run actions such as New Task, Export and Focus Mode</li>
            <li><b>Global search</b> (<code>Ctrl+F</code>) opens the same palette for a quick jump to any object</li>
            <li>Switching projects closes the inspector; reopening a task takes one click or <code>Enter</code></li>
            </ul>
            """),
            ("SORTING", """
            <ul>
            <li>Sidebar projects are ordered by creation time, oldest first</li>
            <li>Overview cards are ordered by last update, newest first</li>
            <li>Tasks inside a project are ordered by creation time, oldest first</li>
            <li>Subtasks inside a task are ordered by creation time, oldest first</li>
            <li>Ideas are ordered by creation time, newest first</li>
            <li>Manual ordering is not supported at the moment</li>
            </ul>
            """),
            ("PROJECTS", """
            <ul>
            <li>Name up to 100 characters, description up to 2000 characters, author up to 50 characters, all with live counters in the dialog.</li>
            <li>Author and link are optional and can be set during creation and edited later.</li>
            <li>The link is validated: a scheme such as <code>https://</code> is required.</li>
            <li>Overview cards show progress, active tasks, overdue count and last update. Click a card to open the project.</li>
            <li>The project screen header shows the name, status badge, overall progress, task and subtask counters. <b>Details</b> reveals author, link, creation date, update date and description.</li>
            <li>Full CRUD: the project screen buttons, <b>Edit -&gt; Edit Project</b> (<code>Ctrl+E</code>), <b>Edit -&gt; Delete Project</b> (<code>Ctrl+D</code>).</li>
            <li>Deleting a project always requires confirmation. If the project contains tasks, you must type its name; the dialog lists how many tasks and subtasks will be deleted.</li>
            <li>Deleting a project is undoable: use <b>Undo</b> in the toast or <code>Ctrl+Z</code>.</li>
            <li>Right-click a project and choose <b>Export to Markdown...</b> to save the project as a Markdown document with its author, tasks and subtasks.</li>
            </ul>
            """),
            ("TASKS", """
            <ul>
            <li>Title up to 100 characters, description up to 2000 characters, both with live counters in the dialog.</li>
            <li>Each row shows a completion checkbox, the title, the priority, subtask progress (<b>done/total</b> with a mini bar) and the due date.</li>
            <li><b>Overdue Nd</b> is shown in red when the due date has passed and the task is not completed.</li>
            <li><b>Quick add:</b> type a title in the field at the bottom of the task list and press <code>Enter</code>. The task is created with low priority and no due date.</li>
            <li>Click a row, double-click it, or press <code>Enter</code> to open the task inspector. Press <code>Space</code> to toggle completion, <code>Delete</code> to remove after confirmation.</li>
            <li>Each row has a <b>...</b> menu with <b>Edit Task</b> and <b>Delete Task</b>.</li>
            <li>Task completion is manual: use the checkbox, the inspector, or <code>Space</code>. Subtask completion does not auto-complete the parent.</li>
            <li><b>Clear Completed</b> is in the <b>...</b> menu of the task list header. It requires confirmation and is undoable.</li>
            <li>Full CRUD: the inspector, context menu, <b>Edit -&gt; Edit Task</b> (<code>Ctrl+Shift+E</code>), <b>Edit -&gt; Delete Task</b> (<code>Ctrl+Shift+D</code>).</li>
            </ul>
            """),
            ("SUBTASKS", """
            <ul>
            <li>Subtasks are simplified: title and priority only.</li>
            <li>Title up to 100 characters, with a live counter in the dialog.</li>
            <li>The subtask list lives in the task inspector and has <b>All</b>, <b>Active</b>, <b>Done</b> filters with counts and a search box.</li>
            <li>Toggle completion with the checkbox on the row, or press <code>Space</code> on the selected row.</li>
            <li><b>Quick add:</b> type a title in the field at the bottom of the inspector and press <code>Enter</code>.</li>
            <li>Double-click a row, or press <code>Enter</code>, to edit. Press <code>Delete</code> to remove after confirmation.</li>
            <li><b>Clear Completed</b> is in the <b>...</b> menu of the inspector. It requires confirmation and is undoable.</li>
            <li>Subtask completion does not change the parent task status. The task must be completed manually.</li>
            <li>Full CRUD: the inspector, context menu, the row <b>...</b> menu.</li>
            </ul>
            """),
            ("IDEAS", """
            <ul>
            <li>Ideas are short standalone notes for the future: plain text plus a creation date. They are neither tasks nor subtasks.</li>
            <li>Ideas live in a dedicated workspace opened from the sidebar; they do not occupy the project workspace.</li>
            <li>Text up to 500 characters with a live counter in the dialog. Newest ideas are listed first.</li>
            <li><b>Quick capture:</b> type in the field at the bottom of the Ideas workspace and press <code>Enter</code>.</li>
            <li>Double-click a row to edit. Press <code>Delete</code> to remove after confirmation.</li>
            <li>Each row has a <b>...</b> menu with <b>Edit Idea</b>, <b>Create Task from Idea</b>, <b>Create Project from Idea</b> and <b>Delete Idea</b>.</li>
            <li>Full CRUD also via the context menu, <b>+ Add Idea</b>, and <b>File -&gt; New Idea</b> (<code>Ctrl+Shift+I</code>).</li>
            <li>Deleting an idea requires confirmation and is undoable.</li>
            </ul>
            """),
            ("CONFIRMATIONS AND UNDO", """
            <ul>
            <li>Every destructive action requires confirmation: deleting a project, task, subtask or idea, and clearing completed items</li>
            <li>Deleting a project with tasks requires typing the project name; the delete button stays disabled until it matches</li>
            <li>The project confirmation lists how many tasks and subtasks will be deleted and previews the first tasks</li>
            <li><code>Cancel</code> is the default action for regular confirmations and <code>Esc</code> closes the dialog without changes</li>
            <li>The <code>Delete</code> key on a list opens the same confirmation; it never deletes directly</li>
            <li>After a confirmed action, a toast with an <b>Undo</b> button appears</li>
            <li>The same action is available from <b>Edit -&gt; Undo Last Delete or Clear</b> (<code>Ctrl+Z</code>)</li>
            <li>Clearing completed tasks or subtasks is undoable as a single step</li>
            <li>Only the most recent destructive action is kept in the undo buffer</li>
            <li>Window geometry, sidebar width, inspector width, filters, focus mode and the last context are restored on the next launch</li>
            <li>UI state is stored separately from project data and survives restarts</li>
            </ul>
            """),
            ("SELECTION AND CONTEXT", """
            <ul>
            <li>Selection is preserved during CRUD operations on the current screen.</li>
            <li>Select a project, open a task, create a subtask - the task and project stay in place.</li>
            <li>Switching projects closes the inspector and clears the selected task.</li>
            <li>The last project, task and idea are remembered as context for the command palette and <code>Ctrl+2</code>, but the app still starts on Overview.</li>
            <li>Programmatic selection updates never emit change signals.</li>
            </ul>
            """),
            ("EXPORT AND IMPORT", """
            <ul>
            <li><b>File -&gt; Export</b> (<code>Ctrl+Shift+S</code>) writes the whole dataset to a single JSON file.</li>
            <li><b>File -&gt; Import</b> (<code>Ctrl+I</code>) replaces the current dataset with a JSON file. <b>This overwrites all existing data.</b> A temporary backup is created automatically before import and removed on success.</li>
            <li><b>File -&gt; Export Project to Markdown...</b> (<code>Ctrl+Shift+M</code>) saves the current project as a Markdown document with name, author, description, link, dates, progress, status, all tasks and subtasks.</li>
            <li>Use Export before Import to keep a copy of your current data if you want to be extra safe.</li>
            </ul>
            """),
            ("DESKTOP INTEGRATION (LINUX)", """
            <ul>
            <li><b>File -&gt; Create Desktop Entry</b> creates a launcher in the application menu and/or on the desktop.</li>
            <li>Choose the application menu (<code>~/.local/share/applications/</code>) and/or the desktop (<code>~/Desktop/</code>).</li>
            <li>After creation you may need to log out and back in for the menu entry to appear.</li>
            <li>The desktop launcher may show "Unsecured Application Launcher" on first launch. Right-click -&gt; <b>Allow Launching</b> (one-time).</li>
            </ul>
            """),
            ("KEYBOARD SHORTCUTS", """
            <table style='border-collapse: collapse;'>
            <tr><td><code>Ctrl+1</code></td><td>Show Overview</td></tr>
            <tr><td><code>Ctrl+2</code></td><td>Open the current or first project</td></tr>
            <tr><td><code>Ctrl+3</code></td><td>Open Ideas</td></tr>
            <tr><td><code>Ctrl+K</code></td><td>Command palette / global search</td></tr>
            <tr><td><code>Ctrl+F</code></td><td>Global search</td></tr>
            <tr><td><code>Ctrl+B</code></td><td>Toggle focus mode</td></tr>
            <tr><td><code>Ctrl+Shift+H</code></td><td>Toggle the statistics panel</td></tr>
            <tr><td><code>Ctrl+Z</code></td><td>Undo the last delete or clear</td></tr>
            <tr><td><code>Esc</code></td><td>Close the task inspector or cancel a dialog</td></tr>
            <tr><td><code>Ctrl+N</code></td><td>New project</td></tr>
            <tr><td><code>Ctrl+T</code></td><td>New task in the current project</td></tr>
            <tr><td><code>Ctrl+Shift+T</code></td><td>New subtask in the current task</td></tr>
            <tr><td><code>Ctrl+Shift+I</code></td><td>New idea</td></tr>
            <tr><td><code>Ctrl+Alt+E</code></td><td>Edit selected idea</td></tr>
            <tr><td><code>Ctrl+Alt+R</code></td><td>Delete selected idea (confirmation)</td></tr>
            <tr><td><code>Ctrl+E</code></td><td>Edit current project</td></tr>
            <tr><td><code>Ctrl+D</code></td><td>Delete current project (confirmation)</td></tr>
            <tr><td><code>Ctrl+Shift+E</code></td><td>Edit current task</td></tr>
            <tr><td><code>Ctrl+Shift+D</code></td><td>Delete current task (confirmation)</td></tr>
            <tr><td><code>Ctrl+I</code></td><td>Import (confirmation)</td></tr>
            <tr><td><code>Ctrl+Shift+S</code></td><td>Export JSON</td></tr>
            <tr><td><code>Ctrl+Shift+M</code></td><td>Export current project to Markdown</td></tr>
            <tr><td><code>F5</code></td><td>Refresh view</td></tr>
            <tr><td><code>F1</code></td><td>Open help</td></tr>
            <tr><td><code>Ctrl+/</code></td><td>Show keyboard shortcuts</td></tr>
            <tr><td><code>Ctrl+A</code></td><td>Open about</td></tr>
            <tr><td><code>Ctrl+Q</code></td><td>Exit application</td></tr>
            <tr><td><code>Enter</code></td><td>Open the inspector or edit the selected item</td></tr>
            <tr><td><code>Space</code></td><td>Toggle selected task or subtask</td></tr>
            <tr><td><code>Delete</code></td><td>Delete selected item (confirmation)</td></tr>
            <tr><td><code>Enter</code></td><td>Submit a quick-add field (tasks, subtasks, ideas)</td></tr>
            </table>
            """),
            ("DATA LOCATION", f"""
            <p>All project data is stored locally:</p>
            <ul>
            <li>Projects, tasks, subtasks, ideas: <code>~/.smart_project_manager/projects.json</code></li>
            <li>Window layout, filters, focus mode and last context: Qt settings storage, separate from the data file (on Linux: <code>~/.config/SmartLegionLab/Smart Project Manager.conf</code>)</li>
            </ul>
            <p>The uninstaller never touches your data. To remove it manually: <code>rm -rf ~/.smart_project_manager</code></p>
            """),
        ]

        html = []
        for title, body in sections:
            html.append(f"<h3>{title}</h3>")
            html.append(body)
        return "".join(html)

    def center_dialog(self):
        if self.parent():
            x = self.parent().x() + (self.parent().width() - self.width()) // 2
            y = self.parent().y() + (self.parent().height() - self.height()) // 2
            self.move(x, y)
