# Smart Project Manager

---

## Overview

**Smart Project Manager** is a desktop application for comprehensive project and task management, built with Python and PyQt5. It provides a hierarchical system for organizing projects, tasks, and subtasks, featuring automatic progress tracking, inline creation, a command palette, list filters, and a dark-themed user interface.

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

### Navigation and Workspace
*   Permanent navigation sidebar: `Overview`, `Ideas`, and the project list
*   `Overview` is the start screen: project cards with progress, active tasks, overdue count and an `Open` action
*   Opening a project switches the workspace to a single project screen with the full task list
*   `Ideas` is a separate workspace, not a permanent pane under the project list
*   Focus mode (`Ctrl+B`) hides the sidebar and gives the workspace the full window width
*   The global statistics panel is always visible in the status bar at the bottom and can be toggled with `Ctrl+Shift+H`
*   Breadcrumb navigation (`Overview > Project > Task`) reflects the current location; `Back` returns to the previous level
*   The task inspector opens on demand on the right and does not permanently shrink the task list

### Task Inspector
*   Opens when a task is selected, by double-click or by `Enter`
*   Shows task title, description, priority, due date, completion status and progress
*   Contains the subtask list with filters, search and quick add
*   `Mark Complete`, `Edit` and `Delete` are available directly in the inspector
*   Closes with the `x` button, `Esc`, or by navigating back
*   Switching projects closes the inspector and keeps the workspace focused on the project

### Search and Filters
*   Search box in the `TASKS` list, filters by task title and description
*   Search box in the task inspector, filters subtasks by title
*   Search box in the `IDEAS` workspace, filters by idea text
*   Task filter chips: `All`, `Active`, `Done`, `Overdue`, each with a live count
*   Subtask filter chips: `All`, `Active`, `Done`, each with a live count
*   Global command palette and search (`Ctrl+K` or `Ctrl+F`) across projects, tasks, subtasks, ideas and actions
*   Search is case-insensitive and matches substrings
*   Each search box has a built-in clear button

### Confirmations and Undo
*   Every destructive action requires confirmation: deleting a project, task, subtask or idea, and clearing completed items
*   Deleting a project with tasks requires typing the project name to confirm
*   The confirmation dialog lists the cascade: how many tasks and subtasks will be deleted
*   `Cancel` is the default action for regular confirmations and `Esc` closes the dialog
*   After a confirmed action, an undo toast appears; `Ctrl+Z` restores the last destructive action
*   Import replaces the entire dataset and requires confirmation

### Project Management
*   Create, edit and delete projects with name, optional description, optional author, and optional link
*   Both the author and the link can be set during creation and edited later
*   Author is limited to 50 characters and validated with a live counter
*   Link input is validated: a scheme (for example `https://`) is required
*   Project name is limited to 100 characters and description to 2000 characters, with live counters
*   Project screen header: status badge, overall progress bar, task and subtask counters
*   The `Details` toggle reveals author, link, creation date, update date and description without consuming space permanently
*   Project cards on `Overview` show progress, active task count, overdue count and last update
*   Full CRUD for projects via the project screen, Edit menu, and `Overview`
*   Delete requires confirmation and is undoable

### Task Management
*   Task rows show a completion checkbox, title, priority, subtask progress (`completed/total` with a mini bar) and due date
*   Overdue tasks are marked as `Overdue Nd` in red
*   Quick add: type a title in the field at the bottom of the task list and press `Enter`
*   Create, edit and delete tasks with a full dialog when description, priority or due date is needed
*   Task title limited to 100 characters and description to 2000 characters, with live counters
*   Task completion is manual: toggle the checkbox in the row, use the inspector, or press `Space` on the selected row; subtask completion does not auto-complete the parent
*   Double-click a row, or press `Enter`, to open the task inspector; press `Delete` to remove the task after confirmation
*   Each row has a `...` menu with `Edit Task` and `Delete Task`
*   Clear completed tasks from the `...` menu in the task list header; the action requires confirmation and is undoable

### Subtasks
*   Simplified subtasks: title and priority only
*   Subtask title limited to 100 characters, with a live counter
*   Mark as completed with a checkbox on the row, or press `Space` on the selected row
*   Quick add: type a title in the field at the bottom of the inspector and press `Enter`
*   Filter chips `All`, `Active`, `Done` with live counts, plus a search box
*   Clear completed subtasks from the `...` menu in the inspector; the action requires confirmation and is undoable
*   Create, edit and delete subtasks; double-click or press `Enter` to edit, `Delete` to remove after confirmation
*   Each row has a `...` menu with `Edit Subtask` and `Delete Subtask`
*   Subtask completion does not change the parent task status

### Ideas
*   Short standalone notes for the future: plain text plus a creation date
*   An idea is neither a task nor a subtask and has no priority, due date or completion state
*   Idea text limited to 500 characters, with a live counter
*   Ideas live in a dedicated workspace opened from the sidebar
*   Quick capture: type in the field at the bottom of the Ideas workspace and press `Enter`
*   Create, edit and delete ideas from the workspace, the context menu, or the `File` and `Edit` menus
*   Double-click a row to edit it
*   Each idea can be turned into a task or a project via the `...` menu or the context menu
*   Deleting an idea requires confirmation and is undoable

### Progress Tracking & Statistics
*   Per-project progress bar in the project header and on Overview cards
*   Per-task progress based on subtasks
*   Global statistics panel in the status bar (always visible by default): projects, tasks, subtasks, ideas, and completion rates
*   The statistics panel uses larger counters and can be hidden or shown with `Ctrl+Shift+H`

### Export
*   Export the entire dataset to a JSON file (`File -> Export...`, `Ctrl+Shift+S`)
*   Import a JSON file back (`File -> Import...`, `Ctrl+I`) with automatic temporary backup
*   Export a single project to a Markdown document (`File -> Export Project to Markdown...`, `Ctrl+Shift+M`), or via the project context menu
*   The Markdown document includes the project name, author, description, link, creation and update dates, progress, status, all tasks with their fields, and all subtasks in a readable hierarchy

### User Interface
*   Dark theme optimized for extended use
*   No decorative borders, only subtle background separation
*   Flat buttons, uppercase section labels with live counters
*   Sidebar navigation, breadcrumbs and a single working surface
*   Task inspector is revealed on demand and does not occupy space when closed
*   Consistent accent palette: priority, status and danger colors only
*   Context menus everywhere for CRUD actions
*   `...` row menus for edit and delete actions
*   Confirmation dialogs for destructive actions and an undo toast afterward
*   Built-in Help, About and Keyboard Shortcuts dialogs accessible from the Help menu

### Data Persistence
*   Automatic saving to `~/.smart_project_manager/projects.json`
*   JSON-based storage for projects, tasks, subtasks and ideas
*   Data loaded automatically on application startup
*   UI state (window geometry, sidebar width, inspector width, filters, focus mode, last context) is stored separately via `QSettings`
*   The application always starts on `Overview`

### Selection and Context
*   Selection in project, task, subtask and idea lists is preserved during CRUD operations on the current screen
*   Programmatic selection updates do not emit change signals
*   The last project, task and idea are remembered as navigation context but are not opened automatically on launch
*   Switching projects closes the task inspector; reopening a task is a single click or `Enter`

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
1.  **Launch the app.** It always opens on `Overview`, not inside an arbitrary project.
2.  **Create a project:** `File -> New Project` (`Ctrl+N`) or **+ Add Project** on `Overview`. Enter a name and, optionally, a description, author and link.
3.  **Open a project:** click it in the sidebar or press `Open` on its Overview card. The workspace switches to the project screen with the full task list.
4.  **Create a task:** type a title in the quick-add field at the bottom of the task list and press `Enter`. For description, priority or due date, use `File -> New Task` (`Ctrl+T`) or **+ Add**.
5.  **Open a task:** click it once, double-click it, or press `Enter`. The task inspector opens on the right.
6.  **Create a subtask:** with the inspector open, type a title in the quick-add field at the bottom and press `Enter`, or use `File -> New Subtask` (`Ctrl+Shift+T`) to set priority.
7.  **Capture an idea:** click `Ideas` in the sidebar, type in the quick-add field and press `Enter`, or use `File -> New Idea` (`Ctrl+Shift+I`).
8.  **Jump anywhere:** press `Ctrl+K` to search projects, tasks, subtasks and ideas, or to run an action.

### Workspace and Navigation

*   The window has a persistent sidebar and a single workspace.
*   Sidebar sections: `Overview`, `Ideas`, and the project list.
*   `Overview` is the start screen. It shows global counters and project cards with progress, active tasks and overdue tasks.
*   Opening a project replaces the workspace content with the project screen. The task inspector appears on the right only when a task is open.
*   `Ideas` replaces the workspace content with the ideas list. It is not visible while working on a project.
*   Breadcrumbs show `Overview > Project > Task`. `Back` returns one level: it closes the inspector first, then returns to Overview.
*   `Focus` (`Ctrl+B`) hides the sidebar. `Ctrl+1`, `Ctrl+2`, `Ctrl+3` switch between Overview, the current project and Ideas.
*   The global statistics panel sits in the status bar and can be toggled with `Ctrl+Shift+H`.
*   Window geometry, sidebar width, inspector width, filters and the last context are restored on the next launch. The initial screen is always Overview.

### Search, Filters and Command Palette

*   The task list has a search box that filters tasks of the current project by title and description.
*   The task inspector has a search box that filters subtasks by title.
*   The Ideas workspace has a search box that filters ideas by text.
*   The task list has filter chips `All`, `Active`, `Done`, `Overdue`. The inspector has `All`, `Active`, `Done` for subtasks. Each chip shows a live count.
*   Search and filters combine. Section labels show total counts, not filtered counts.
*   `Ctrl+K` opens the command palette: it searches every project, task, subtask and idea, and lists actions such as New Task, Export and Focus Mode.
*   `Ctrl+F` opens the same palette for a quick global search.

### Sorting

*   The sidebar project list is ordered by creation time, oldest first.
*   Overview cards are ordered by last update, newest first.
*   Tasks inside a project are ordered by creation time, oldest first.
*   Subtasks inside a task are ordered by creation time, oldest first.
*   Ideas are ordered by creation time, newest first.
*   Manual ordering is not supported.

### Confirmations and Undo

Destructive actions are guarded in two layers.

**Confirmation**

*   Deleting a project, task, subtask or idea always opens a confirmation dialog.
*   Deleting a project that contains tasks requires typing the project name; the delete button stays disabled until the name matches.
*   The project dialog lists how many tasks and subtasks will be deleted and previews the first tasks.
*   `Clear Completed` for tasks and subtasks also requires confirmation.
*   `Cancel` is the default action for regular confirmations. `Esc` closes the dialog without changes.
*   The `Delete` key on a list opens the same confirmation; it never deletes directly.

**Undo**

After a confirmed action, a toast with an `Undo` button appears. The same action is available from `Edit -> Undo Last Delete or Clear` (`Ctrl+Z`). Clearing completed items is undone as one step. Only the most recent destructive action is kept in the undo buffer.

### Projects

*   Name is limited to 100 characters and description to 2000 characters. Both have live counters in the dialog.
*   Author is optional, limited to 50 characters, with a live counter in the dialog.
*   The optional link is validated: a scheme such as `https://` is required.
*   Both author and link can be set during creation and edited later.
*   The project screen header shows the name, status badge, overall progress, task and subtask counters. `Details` reveals author, link, creation date, update date and description.
*   Full CRUD: the project screen buttons, `Edit -> Edit Project` (`Ctrl+E`), `Edit -> Delete Project` (`Ctrl+D`), and `Overview`.
*   Deleting a project with tasks requires typing its name. The cascade is shown before deletion.
*   Deleting a project is undoable with the toast or `Ctrl+Z`.
*   Right-click a project and choose **Export to Markdown...** to save it as a Markdown document.

### Tasks

*   Title is limited to 100 characters and description to 2000 characters. Both have live counters in the dialog.
*   Each row shows a completion checkbox, the title, the priority, subtask progress (`done/total` with a mini bar) and the due date. Overdue tasks show `Overdue Nd` in red.
*   Quick add: type a title in the field at the bottom of the task list and press `Enter`. The task is created with low priority and no due date.
*   Click a row, double-click it, or press `Enter` to open the inspector. Press `Space` to toggle completion and `Delete` to remove after confirmation.
*   Each row has a `...` menu with `Edit Task` and `Delete Task`.
*   Task completion is manual. Subtask completion does not auto-complete the parent task.
*   `Clear Completed` is in the `...` menu of the task list header. It requires confirmation and is undoable.
*   Full CRUD: the task inspector, context menu, `Edit -> Edit Task` (`Ctrl+Shift+E`), `Edit -> Delete Task` (`Ctrl+Shift+D`).

### Subtasks

*   Subtasks are simplified: title and priority only.
*   Title is limited to 100 characters, with a live counter in the dialog.
*   The subtask list lives inside the task inspector and has `All`, `Active`, `Done` filters with counts and a search box.
*   Mark a subtask complete with the checkbox on the row, or press `Space`.
*   Quick add: type a title in the field at the bottom of the inspector and press `Enter`.
*   Double-click a row, or press `Enter`, to edit. Press `Delete` to remove after confirmation.
*   `Clear Completed` is in the `...` menu of the inspector. It requires confirmation and is undoable.
*   Full CRUD: context menu, the row `...` menu, or the inspector buttons.
*   Subtask completion does not change the parent task status.

### Ideas

*   An idea is a short note for the future: plain text plus a creation date. It is neither a task nor a subtask.
*   Text is limited to 500 characters, with a live counter in the dialog.
*   Ideas live in a dedicated workspace opened from the sidebar; they do not occupy the project workspace.
*   Newest ideas are listed first, and each row shows the text with its creation date.
*   Quick capture: type in the field at the bottom of the Ideas workspace and press `Enter`.
*   Full CRUD: the row `...` menu, the context menu, **+ Add Idea**, `File -> New Idea` (`Ctrl+Shift+I`), double-click to edit, or `Delete` to remove after confirmation.
*   `Create Task from Idea` converts an idea into a task in the current project (or lets you pick a project). `Create Project from Idea` opens the project dialog prefilled with the idea text.
*   Deleting an idea requires confirmation and is undoable.

### Export

*   **Export to JSON:** `File -> Export...` (`Ctrl+Shift+S`) writes the whole dataset (projects, tasks, subtasks, ideas) to a single JSON file.
*   **Import JSON:** `File -> Import...` (`Ctrl+I`) replaces the current dataset, with a temporary backup of the current file created first. The replacement requires confirmation.
*   **Export project to Markdown:** `File -> Export Project to Markdown...` (`Ctrl+Shift+M`), or right-click a project in the list and choose **Export to Markdown...**. Saves the selected project as a readable `.md` document with name, author, description, link, dates, progress, status, all tasks and their subtasks.

### Selection and Context

*   Selection is preserved during CRUD operations on the current screen.
*   Switching projects closes the inspector and clears the selected task.
*   The last project, task and idea are restored as context for the command palette and `Ctrl+2`, but the application still starts on Overview.
*   Programmatic selection updates do not emit change signals.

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
| `Ctrl+1`         | Show Overview                         |
| `Ctrl+2`         | Open the current or first project     |
| `Ctrl+3`         | Open Ideas                            |
| `Ctrl+K`         | Command palette and global search     |
| `Ctrl+F`         | Global search                         |
| `Ctrl+B`         | Toggle focus mode                     |
| `Ctrl+Shift+H`   | Toggle the statistics bar             |
| `Ctrl+Z`         | Undo the last delete or clear         |
| `Esc`            | Close the task inspector              |
| `Ctrl+N`         | New project                           |
| `Ctrl+T`         | New task in the current project       |
| `Ctrl+Shift+T`   | New subtask in the current task       |
| `Ctrl+Shift+I`   | New idea                              |
| `Ctrl+E`         | Edit current project                  |
| `Ctrl+D`         | Delete current project (confirmation) |
| `Ctrl+Shift+E`   | Edit current task                     |
| `Ctrl+Shift+D`   | Delete current task (confirmation)    |
| `Ctrl+Alt+E`     | Edit selected idea                    |
| `Ctrl+Alt+R`     | Delete selected idea (confirmation)   |
| `Ctrl+I`         | Import JSON (confirmation)            |
| `Ctrl+Shift+S`   | Export JSON                           |
| `Ctrl+Shift+M`   | Export current project to Markdown    |
| `F5`             | Refresh view                          |
| `F1`             | Open help                             |
| `Ctrl+/`         | Show keyboard shortcuts dialog        |
| `Ctrl+A`         | Open about                            |
| `Ctrl+Q`         | Exit application                      |
| `Enter`          | Open inspector or edit selected item  |
| `Space`          | Toggle selected task or subtask       |
| `Delete`         | Delete selected item (confirmation)   |

---

## Data Storage

| Item           | Path                                                       |
|----------------|------------------------------------------------------------|
| Projects, tasks, subtasks, ideas | `~/.smart_project_manager/projects.json`                   |
| UI layout, filters, last selection | Qt settings storage (Linux: `~/.config/SmartLegionLab/Smart Project Manager.conf`) |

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

