# Smart Project Manager

---

## Overview

**Smart Project Manager** is a desktop application for comprehensive project and task management, built with Python and PyQt5. It provides a hierarchical system for organizing projects, tasks, and subtasks, featuring automatic progress tracking and a dark-themed user interface.

*   **Author:** Alexander Suvorov
*   **GitHub:** [smartlegionlab](https://github.com/smartlegionlab)

---

[![GitHub release (latest by date)](https://img.shields.io/github/v/release/smartlegionlab/smart-project-manager)](https://github.com/smartlegionlab/smart-project-manager/)
![GitHub top language](https://img.shields.io/github/languages/top/smartlegionlab/smart-project-manager)
[![GitHub](https://img.shields.io/github/license/smartlegionlab/smart-project-manager)](https://github.com/smartlegionlab/smart-project-manager/blob/master/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/smartlegionlab/smart-project-manager?style=social)](https://github.com/smartlegionlab/smart-project-manager/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/smartlegionlab/smart-project-manager?style=social)](https://github.com/smartlegionlab/smart-project-manager/network/members)

---

## Screenshot

![Smart Project Manager](https://github.com/smartlegionlab/smart-project-manager/blob/master/data/images/smart-project-manager.png)

---

## Features

### Three-Pane Splitter Workspace
*   Left pane: project list on top, ideas list below, separated by a draggable splitter
*   Top-right: project card with status, counters and overall progress
*   Bottom-right, two panes side by side: task list and the selected task with its subtasks
*   Splitter handles are resizable; panes never collapse completely
*   Each pane has a strict uppercase label (`PROJECTS`, `IDEAS`, `PROJECT`, `TASKS`, `TASK`, `SUBTASKS`) with a live counter in parentheses

### Search
*   Dedicated search box in the `PROJECTS` pane, filters by project name and description
*   Dedicated search box in the `IDEAS` pane, filters by idea text
*   Dedicated search box in the `TASKS` pane, filters by task title and description
*   Dedicated search box in the `SUBTASKS` pane, filters by subtask title
*   Search is case-insensitive and matches substrings
*   Each search box has a built-in clear button
*   Searches are independent of each other, so you can narrow down projects, then tasks, then subtasks
*   Selection is preserved across CRUD operations, even if the current project or task is temporarily filtered out

### Sorting
*   Projects are always shown ordered by creation time, oldest first
*   Tasks inside a project are always shown ordered by creation time, oldest first
*   Subtasks inside a task are always shown ordered by creation time, oldest first
*   Ideas are always shown ordered by creation time, newest first
*   Manual ordering is not supported at the moment

### Project Management
*   Create, edit and delete projects with name, optional description, optional author, and optional link
*   Both the author and the link can be set during creation and edited later
*   Author is limited to 50 characters and validated with a live counter
*   Link input is validated: a scheme (for example `https://`) is required
*   Project name is limited to 100 characters and description to 2000 characters, with live counters
*   Full CRUD for projects via context menu, Edit menu, and the project card buttons

### Task Management
*   Task list with inline visual state (status dot, title, priority, progress, due date)
*   Create, edit and delete tasks
*   Task title limited to 100 characters and description to 2000 characters, with live counters
*   Task completion is manual: toggle the task yourself, subtask completion does not auto-complete the parent
*   Clear completed tasks with the `Clear Completed (N)` button in the TASKS pane
*   Toggle completion, edit and delete directly from the task list context menu or the task header

### Subtasks
*   Simplified subtasks: title and priority only
*   Subtask title limited to 100 characters, with a live counter
*   Mark as completed with a checkbox on the row, or via context menu
*   Clear completed subtasks with the `Clear Completed (N)` button in the SUBTASKS pane
*   Create, edit and delete subtasks
*   Subtask completion does not change the parent task status

### Ideas
*   Short standalone notes for the future: plain text plus a creation date
*   An idea is neither a task nor a subtask and has no priority, due date or completion state
*   Idea text limited to 500 characters, with a live counter
*   Create, edit and delete ideas from the pane header, the context menu, or the `File` and `Edit` menus
*   Double-click a row to edit it
*   The `IDEAS` pane sits under `PROJECTS` in the left column and is resizable

### Progress Tracking & Statistics
*   Per-project progress bar in the project card
*   Per-task progress based on subtasks
*   Compact global statistics panel in the status bar (always visible): projects, tasks, subtasks, ideas, and completion rates

### Export
*   Export the entire dataset to a JSON file (`File -> Export...`, `Ctrl+Shift+S`)
*   Import a JSON file back (`File -> Import...`, `Ctrl+I`) with automatic temporary backup
*   Export a single project to a Markdown document (`File -> Export Project to Markdown...`, `Ctrl+Shift+M`), or via the project context menu
*   The Markdown document includes the project name, author, description, link, creation and update dates, progress, status, all tasks with their fields, and all subtasks in a readable hierarchy

### User Interface
*   Dark theme optimized for extended use
*   No decorative borders, only subtle background separation between panes
*   Flat buttons, uppercase panel headers with live counters
*   Context menus everywhere for CRUD actions
*   Built-in Help, About and Keyboard Shortcuts dialogs accessible from the Help menu

### Data Persistence
*   Automatic saving to `~/.smart_project_manager/projects.json`
*   JSON-based storage for projects, tasks, subtasks and ideas
*   Data loaded automatically on application startup

### Stable Selection
*   Selection in all three lists is preserved across any CRUD operation
*   Programmatic selection updates do not emit change signals
*   A single reload path restores project, task and subtask selection consistently

---

## Requirements

*   Python 3.7 or higher
*   Git (only for the installer)
*   curl (only for the installer)
*   PyQt5 - versions pinned in `requirements.txt`:
    *   `PyQt5==5.15.9`
    *   `PyQt5-Qt5==5.15.18`
    *   `PyQt5_sip==12.17.2`

---

## Installation

There are **two independent ways** to use this application:

*   **Run from source** - clone the repo, create a virtual environment, launch manually. Nothing is installed system-wide.
*   **Install system-wide** - one command creates a menu entry. Desktop shortcut is opt-in.

Choose one. They are not meant to be combined.

### Option 1 - Run from Source (no system install)

Use this if you just want to try the app or run it manually from a folder.

```bash
# 1. Clone the repository
git clone https://github.com/smartlegionlab/smart-project-manager.git
cd smart-project-manager

# 2. Create a virtual environment
python3 -m venv venv

# 3. Activate it
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Launch the app
python app.py
```

To run it again later:

```bash
cd smart-project-manager
source venv/bin/activate
python app.py
```

Nothing is installed system-wide. The app runs from this folder.

### Option 2 - Install System-Wide (recommended)

Use this if you want the app in your application menu.

#### One-command install

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/install.sh | bash
```

**What the installer does:**

1. Downloads the source code from GitHub.
2. Installs the application to `~/.local/share/smart-project-manager/`.
   No root, no sudo - everything lives inside your home directory.
3. Creates a dedicated Python virtual environment at `~/.local/share/smart-project-manager/venv/` and installs dependencies into it.
4. Registers the app in your desktop environment by creating `~/.local/share/applications/smart-project-manager.desktop`.
5. Refreshes the desktop database so the menu entry appears without a full re-login on most systems.

**Launch after install:**
*   Application menu -> **Smart Project Manager**

**Desktop shortcut (opt-in):**

By default, no Desktop shortcut is created. This is intentional - on GNOME (default on Ubuntu), desktop icons are hidden by default, which would make a shortcut invisible and confusing.

To also create a Desktop shortcut during install, pass the `SPM_CREATE_DESKTOP_SHORTCUT=1` environment variable to **bash** - the second command in the pipeline:

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/install.sh | SPM_CREATE_DESKTOP_SHORTCUT=1 bash
```

Or export it first, then run the normal installer:

```bash
export SPM_CREATE_DESKTOP_SHORTCUT=1
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/install.sh | bash
```

> **Note:** Writing `SPM_CREATE_DESKTOP_SHORTCUT=1 curl ... | bash` does **not** work - in a shell pipeline, an environment variable prefix applies only to the command on the **left** side of the `|`. The variable never reaches `bash`, which is on the right side. Pass it to `bash` directly, or `export` it beforehand.

**Notes:**
*   On GNOME (default on Ubuntu), desktop icons may be hidden by default. Enable Desktop Icons in GNOME Tweaks to see the shortcut.
*   The Desktop shortcut may show an **"Unsecured Application Launcher"** warning. Right-click -> **Allow Launching** (one-time action).
*   If the menu entry does not appear immediately, log out and back in.

#### Alternative - install from a cloned repo

If you already cloned the repository, you can run the installer locally:

```bash
cd smart-project-manager
./install.sh
```

It works the same way. It ignores any local `venv/` and creates its own under `~/.local/share/smart-project-manager/venv/`.

### Uninstall

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/uninstall.sh | bash
```

**What the uninstaller removes:**
*   `~/.local/share/smart-project-manager/` - the application and its venv
*   `~/.local/share/applications/smart-project-manager.desktop` - the menu entry
*   `~/Desktop/smart-project-manager.desktop` - the Desktop shortcut (if present)

**What the uninstaller never touches:**
*   `~/.smart_project_manager/projects.json` - your projects, tasks, subtasks and ideas. It is your data. Only you decide what to do with it.

If you want to remove your data as well, run after uninstall:

```bash
rm -rf ~/.smart_project_manager
```

### Installation Paths

| Item                       | Path                                                              |
|----------------------------|-------------------------------------------------------------------|
| Application files          | `~/.local/share/smart-project-manager/`                           |
| Virtual environment        | `~/.local/share/smart-project-manager/venv/`                      |
| Application menu entry     | `~/.local/share/applications/smart-project-manager.desktop`       |
| Desktop shortcut (opt-in)  | `~/Desktop/smart-project-manager.desktop`                         |
| User data (projects)       | `~/.smart_project_manager/projects.json`                          |

---

## How to Use

### Getting Started
1.  **Create a project:** `File -> New Project` (`Ctrl+N`) or the **+ New** button in the `PROJECTS` pane. Enter a name and, optionally, a description, author and link.
2.  **Select a project:** click it in the `PROJECTS` list on the left. The project card in the top-right and the task list in the bottom-left update automatically.
3.  **Create a task:** with a project selected, use `File -> New Task` (`Ctrl+T`) or the **+ Add** button in the `TASKS` pane.
4.  **Select a task:** click it in the `TASKS` list. The `TASK` header and the `SUBTASKS` list update automatically.
5.  **Create a subtask:** with a task selected, use `File -> New Subtask` (`Ctrl+Shift+T`) or the **+ Add** button in the `SUBTASKS` pane. Fill in title and priority.
6.  **Capture an idea:** use `File -> New Idea` (`Ctrl+Shift+I`) or the **+ Add** button in the `IDEAS` pane under the project list. Enter a short note - it is saved with today's date.

### Workspace Layout

*   The window is split into three logical areas, each with its own header.
*   The vertical splitter on the left separates the project list from the workspace.
*   The left column is split vertically into the project list (top) and the ideas list (bottom).
*   The workspace is split vertically into the project card (top) and the task/subtask area (bottom).
*   The task/subtask area is split horizontally into the task list (left) and the selected task with its subtasks (right).
*   All splitter handles are draggable. Panes never collapse completely, so you cannot accidentally hide the project list or the task list.

### Search

Each pane has its own search box:

*   **PROJECTS** - filters projects by name and description
*   **IDEAS** - filters ideas by text
*   **TASKS** - filters tasks of the current project by title and description
*   **SUBTASKS** - filters subtasks of the current task by title

Search is case-insensitive, matches substrings, and each box has a built-in clear button. Searches are independent, so you can combine them to narrow the workspace. Panel counters (`PROJECTS (N)`, `IDEAS (N)`, `TASKS (N)`, `SUBTASKS (N)`) always show the total count, not the filtered count.

### Sorting

*   Projects are ordered by creation time, oldest first.
*   Tasks inside a project are ordered by creation time, oldest first.
*   Subtasks inside a task are ordered by creation time, oldest first.
*   Ideas are ordered by creation time, newest first.
*   Manual ordering is not supported.

### Projects

*   Name is limited to 100 characters and description to 2000 characters. Both have live counters in the dialog.
*   Author is optional, limited to 50 characters, with a live counter in the dialog.
*   The optional link is validated: a scheme such as `https://` is required.
*   Both author and link can be set during creation and edited later.
*   The project card shows the name, author (`Author: ...` or `Author: Not specified`), description, optional link, status badge, and five tiles: `TASKS`, `SUBTASKS`, `PROGRESS`, `CREATED`, `UPDATED`.
*   Full CRUD: context menu in the project list, `Edit -> Edit Project` (`Ctrl+E`), `Edit -> Delete Project` (`Ctrl+D`), and the `Edit` / `Delete` buttons on the project card.
*   Right-click a project and choose **Export to Markdown...** to save it as a Markdown document.

### Tasks

*   Title is limited to 100 characters and description to 2000 characters. Both have live counters in the dialog.
*   The task list shows a status dot, the title, the priority, the progress and the due date.
*   Task completion is manual. Click the toggle button in the `TASK` header, or right-click in the list and choose `Mark as Complete` / `Mark as Pending`. Subtask completion does not auto-complete the parent task.
*   The `Clear Completed (N)` button in the `TASKS` pane removes all completed tasks in the current project after a confirmation prompt.
*   Full CRUD: context menu in the task list, `Edit -> Edit Task` (`Ctrl+Shift+E`), `Edit -> Delete Task` (`Ctrl+Shift+D`), and the buttons in the `TASK` header.

### Subtasks

*   Subtasks are simplified: title and priority only.
*   Title is limited to 100 characters, with a live counter in the dialog.
*   Mark a subtask complete with the checkbox on the row, or via the context menu.
*   The `Clear Completed (N)` button in the `SUBTASKS` pane removes all completed subtasks of the current task after a confirmation prompt.
*   Full CRUD: context menu in the `SUBTASKS` list, or **+ Add** in the `SUBTASKS` pane header.
*   Subtask completion does not change the parent task status.

### Ideas

*   An idea is a short note for the future: plain text plus a creation date. It is neither a task nor a subtask, so it has no priority, due date or completion state.
*   Text is limited to 500 characters, with a live counter in the dialog.
*   The `IDEAS` pane sits under `PROJECTS` in the left column; drag the splitter handle to resize both.
*   Newest ideas are listed first, and each row shows the text with its creation date.
*   Full CRUD: **+ Add** in the `IDEAS` header, `File -> New Idea` (`Ctrl+Shift+I`), double-click a row to edit, or right-click for **Edit Idea** / **Delete Idea** (`Ctrl+Alt+E` / `Ctrl+Alt+R`).
*   The pane header shows the total count, for example `IDEAS (4)`; the global idea counter is in the status bar.

### Export

*   **Export to JSON:** `File -> Export...` (`Ctrl+Shift+S`) writes the whole dataset (projects, tasks, subtasks, ideas) to a single JSON file.
*   **Import JSON:** `File -> Import...` (`Ctrl+I`) replaces the current dataset, with a temporary backup of the current file created first.
*   **Export project to Markdown:** `File -> Export Project to Markdown...` (`Ctrl+Shift+M`), or right-click a project in the list and choose **Export to Markdown...**. Saves the selected project as a readable `.md` document with name, author, description, link, dates, progress, status, all tasks and their subtasks.

### Stable Selection

Selection in the project, task and subtask lists is preserved across every CRUD operation. For example:

*   Select a project, select a task, then create a new subtask. The task and project selections stay in place.
*   Select a project, select a task, switch to another project, then come back. The previously selected task is restored.
*   Toggle a task or subtask. The corresponding row remains selected.

This works because:

*   Programmatic selection updates do not emit change signals.
*   A single reload path restores project, task, and subtask selection consistently.

---

### Desktop Integration (Linux)

> **Note:** If you installed the app via `install.sh`, the application menu entry is already created automatically. The in-app option described below is useful when you run the app manually from a custom location, or when you want to add a Desktop shortcut on demand. It is also the recommended way for development: it creates a shortcut pointing to the **currently running instance** (your working copy), not to a copy under `~/.local/share/`.

**Creating Application Shortcuts:**

The application allows you to create desktop entries directly from the menu:

1. **Go to File -> Create Desktop Entry**
2. **Choose locations:**
   *   Application Menu (`~/.local/share/applications/`) - adds to system app menu
   *   Desktop (`~/Desktop/`) - creates shortcut on desktop
3. **Click "Create Entry"**

**What happens:**
*   Creates `.desktop` file(s) with proper configuration
*   Sets executable permissions automatically
*   Uses application icon if available

**After creation:**
*   **Application Menu**: log out and back in (or restart desktop) for the entry to appear
*   **Desktop shortcut**: may show "Unsecured Application Launcher" warning
    *   Right-click on shortcut -> "Allow Launching" or "Trust"
    *   This is a one-time security confirmation

**Note:** this feature is only available on Linux systems with desktop environments that support `.desktop` files (GNOME, KDE, XFCE, etc.).

---

### Keyboard Shortcuts

| Shortcut         | Action                                |
|------------------|---------------------------------------|
| `Ctrl+N`         | New project                           |
| `Ctrl+T`         | New task in the current project       |
| `Ctrl+Shift+T`   | New subtask in the current task       |
| `Ctrl+Shift+I`   | New idea                              |
| `Ctrl+E`         | Edit current project                  |
| `Ctrl+D`         | Delete current project                |
| `Ctrl+Shift+E`   | Edit current task                     |
| `Ctrl+Shift+D`   | Delete current task                   |
| `Ctrl+Alt+E`     | Edit selected idea                    |
| `Ctrl+Alt+R`     | Delete selected idea                  |
| `Ctrl+I`         | Import JSON                           |
| `Ctrl+Shift+S`   | Export JSON                           |
| `Ctrl+Shift+M`   | Export current project to Markdown    |
| `F5`             | Refresh view                          |
| `F1`             | Open help                             |
| `Ctrl+/`         | Show keyboard shortcuts dialog        |
| `Ctrl+A`         | Open about                            |
| `Ctrl+Q`         | Exit application                      |

---

## Data Storage

| Item           | Path                                                       |
|----------------|------------------------------------------------------------|
| Projects, tasks, subtasks, ideas | `~/.smart_project_manager/projects.json`                   |

### Data Format Notes

*   Top-level keys are `projects`, `tasks`, `subtasks` and `ideas`, each an object keyed by id.
*   `projects` entries may contain `link` (optional string) and `author` (optional string, up to 50 characters).
*   `subtasks` entries contain only `id`, `title`, `priority`, `completed`, `task_id`, `project_id`, and timestamps.
*   `ideas` entries contain `id`, `text`, `created_at` and `updated_at`.
*   Older data files with `labels` on tasks still load correctly; the `labels` field is ignored on import.
*   Older data files with `task_order` on projects still load correctly; the `task_order` field is ignored. Manual task ordering is not supported.
*   Older data files without `author` load correctly; the project gets `author = null` and the UI shows `Author: Not specified`.
*   Older data files without an `ideas` key load correctly; the ideas list starts empty.
*   Exports from this version no longer include `labels` or `task_order` in the data.
*   Markdown export is read-only and does not affect the stored JSON data.

---

## License

This project is licensed under the **BSD 3-Clause License**. See the [`LICENSE`](LICENSE) file in the project repository for full details.

---

**Copyright (c) 2026, Alexander Suvorov. All rights reserved.**

---

## Disclaimer

**By using this software, you agree to the full disclaimer terms.**

**Summary:** Software provided "AS IS" without warranty. You assume all risks.

**Full legal disclaimer:** See [DISCLAIMER.md](https://github.com/smartlegionlab/smart-project-manager/blob/master/DISCLAIMER.md)

