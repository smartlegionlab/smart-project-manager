# Smart Project Manager

Desktop application for project and task management. Python 3, PyQt5, local JSON storage.

Projects contain tasks, tasks contain subtasks. Ideas are standalone notes stored alongside them. Progress is computed from completed tasks and subtasks.

* Author: Alexander Suvorov
* GitHub: [smartlegionlab](https://github.com/smartlegionlab)

[![GitHub release (latest by date)](https://img.shields.io/github/v/release/smartlegionlab/smart-project-manager)](https://github.com/smartlegionlab/smart-project-manager/)
![GitHub top language](https://img.shields.io/github/languages/top/smartlegionlab/smart-project-manager)
[![GitHub](https://img.shields.io/github/license/smartlegionlab/smart-project-manager)](https://github.com/smartlegionlab/smart-project-manager/blob/master/LICENSE)

## Screenshot

![Smart Project Manager](https://github.com/smartlegionlab/smart-project-manager/blob/master/data/images/smart-project-manager.png)

## Features

Workspace, left column:

* `PROJECTS` list on top, `IDEAS` list below, separated by a vertical splitter
* Both lists have a header counter, a search box and a context menu

Workspace, right column:

* `PROJECT` card: name, author, description, link, status, progress bar, counters
* `TASKS` list next to the selected `TASK` card and its `SUBTASKS` list
* Splitter handles are draggable. Panes do not collapse to zero height or width

Data model:

* Project: name, optional description, author, link
* Task: title, description, priority, due date, completion state
* Subtask: title, priority, completion state
* Idea: text and creation date. No priority, due date or completion state

Limits, enforced with live counters in the dialogs:

| Field               | Limit           |
|---------------------|-----------------|
| Project name        | 100 characters  |
| Project description | 2000 characters |
| Project author      | 50 characters   |
| Task title          | 100 characters  |
| Task description    | 2000 characters |
| Subtask title       | 100 characters  |
| Idea text           | 500 characters  |

Behavior:

* Project links must include a scheme, for example `https://`
* Task completion is manual. Subtask completion does not complete the parent task
* Subtask completion is independent of the parent task state
* `Clear Completed (N)` deletes completed tasks of the current project after confirmation
* Search is case-insensitive, matches substrings, and is independent per pane
* Panel counters show totals, not filtered counts
* Selection of project and task survives every create, update and delete operation
* Ideas are sorted newest first, projects, tasks and subtasks oldest first
* Manual ordering is not supported

Storage and exchange:

* Data is saved automatically to `~/.smart_project_manager/projects.json`
* JSON export and import of the whole dataset, Markdown export of a single project
* Import creates a temporary backup of the current file and removes it on success

## Requirements

* Python 3.7 or newer
* PyQt5, pinned in `requirements.txt`:
  * `PyQt5==5.15.9`
  * `PyQt5-Qt5==5.15.18`
  * `PyQt5_sip==12.17.2`
* `git` for `install.sh`
* `curl` to download the installer script
* Linux with a `.desktop` capable desktop environment for menu entries and shortcuts

## Installation

Two independent options. Pick one.

### Run from source

```bash
git clone https://github.com/smartlegionlab/smart-project-manager.git
cd smart-project-manager

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python app.py
```

Later runs:

```bash
cd smart-project-manager
source venv/bin/activate
python app.py
```

Nothing is installed outside the repository directory.

### System-wide install

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/install.sh | bash
```

The script:

1. Clones the repository into a temporary directory.
2. Copies the sources to `~/.local/share/smart-project-manager/`.
3. Creates a virtual environment at `~/.local/share/smart-project-manager/venv/` and installs `requirements.txt` into it.
4. Writes `~/.local/share/applications/smart-project-manager.desktop`.
5. Runs `update-desktop-database` when available.

No root or sudo is used. Launch from the application menu.

Desktop shortcut is opt-in. Pass the variable to `bash`, not to `curl`:

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/install.sh | SPM_CREATE_DESKTOP_SHORTCUT=1 bash
```

```bash
export SPM_CREATE_DESKTOP_SHORTCUT=1
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/install.sh | bash
```

`SPM_CREATE_DESKTOP_SHORTCUT=1 curl ... | bash` has no effect: in a pipeline the prefix applies to the left command, so `bash` never sees the variable.

Installer notes:

* GNOME hides desktop icons by default. Enable Desktop Icons in GNOME Tweaks to see the shortcut
* The shortcut may show "Unsecured Application Launcher". Use right-click, Allow Launching, once
* If the menu entry is missing, log out and log in again

Install from a cloned repository:

```bash
cd smart-project-manager
./install.sh
```

The installer ignores a local `venv/` and creates its own under `~/.local/share/smart-project-manager/venv/`.

### Uninstall

```bash
curl -fsSL https://raw.githubusercontent.com/smartlegionlab/smart-project-manager/master/uninstall.sh | bash
```

Removed:

* `~/.local/share/smart-project-manager/`
* `~/.local/share/applications/smart-project-manager.desktop`
* `~/Desktop/smart-project-manager.desktop`, if present

Kept:

* `~/.smart_project_manager/projects.json`

Remove the data manually:

```bash
rm -rf ~/.smart_project_manager
```

### Paths

| Item                     | Path                                                        |
|--------------------------|-------------------------------------------------------------|
| Application files        | `~/.local/share/smart-project-manager/`                     |
| Virtual environment      | `~/.local/share/smart-project-manager/venv/`                |
| Menu entry               | `~/.local/share/applications/smart-project-manager.desktop` |
| Desktop shortcut, opt-in | `~/Desktop/smart-project-manager.desktop`                   |
| User data                | `~/.smart_project_manager/projects.json`                    |

## Usage

### First steps

1. `File -> New Project` (`Ctrl+N`) or `+ New` in `PROJECTS`. Name is required, description, author and link are optional.
2. Select the project. The `PROJECT` card and the `TASKS` list update.
3. `File -> New Task` (`Ctrl+T`) or `+ Add` in `TASKS`. Set title, description, priority, due date.
4. Select the task. The `TASK` card and the `SUBTASKS` list update.
5. `File -> New Subtask` (`Ctrl+Shift+T`) or `+ Add` in `SUBTASKS`. Set title and priority.
6. `File -> New Idea` (`Ctrl+Shift+I`) or `+ Add` in `IDEAS`. Enter text, the creation date is set automatically.

### Search

| Pane       | Matches                                   |
|------------|-------------------------------------------|
| `PROJECTS` | name, description                         |
| `IDEAS`    | text                                      |
| `TASKS`    | title, description of the current project |
| `SUBTASKS` | title of the current task                 |

Each box has a clear button. Filters do not affect panel counters.

### Editing and deletion

Projects:

* Context menu in the list
* `Edit -> Edit Project` (`Ctrl+E`), `Edit -> Delete Project` (`Ctrl+D`)
* `Edit` and `Delete` buttons on the project card

Tasks:

* Context menu in the list, including `Mark as Complete` and `Mark as Pending`
* `Edit -> Edit Task` (`Ctrl+Shift+E`), `Edit -> Delete Task` (`Ctrl+Shift+D`)
* Toggle, edit and delete buttons in the `TASK` card

Subtasks:

* Checkbox on the row, context menu
* `+ Add` in the `SUBTASKS` header

Ideas:

* `+ Add` in the `IDEAS` header, double-click a row
* Context menu, `Edit -> Edit Idea` (`Ctrl+Alt+E`), `Edit -> Delete Idea` (`Ctrl+Alt+R`)

### Export and import

* `File -> Export...` (`Ctrl+Shift+S`) writes projects, tasks, subtasks and ideas to one JSON file
* `File -> Import...` (`Ctrl+I`) replaces the current dataset. A temporary backup of the current file is created first
* `File -> Export Project to Markdown...` (`Ctrl+Shift+M`), or the project context menu, writes one `.md` file

The Markdown document contains project name, author, description, link, creation and update dates, progress, status, all tasks with their fields and all subtasks. Export does not modify stored data.

### Desktop integration

Available on Linux in the application menu: `File -> Create Desktop Entry`.

Targets:

* Application menu: `~/.local/share/applications/`
* Desktop: `~/Desktop/`

The generated `.desktop` file points to the running instance and uses the application icon when present. Permissions are set automatically. After creating a menu entry, log out and back in, or restart the desktop. A desktop shortcut may require Allow Launching once.

An entry created by `install.sh` points to `~/.local/share/smart-project-manager/`, not to a working copy.

### Keyboard shortcuts

| Shortcut       | Action                             |
|----------------|------------------------------------|
| `Ctrl+N`       | New project                        |
| `Ctrl+T`       | New task in the current project    |
| `Ctrl+Shift+T` | New subtask in the current task    |
| `Ctrl+Shift+I` | New idea                           |
| `Ctrl+E`       | Edit current project               |
| `Ctrl+D`       | Delete current project             |
| `Ctrl+Shift+E` | Edit current task                  |
| `Ctrl+Shift+D` | Delete current task                |
| `Ctrl+Alt+E`   | Edit selected idea                 |
| `Ctrl+Alt+R`   | Delete selected idea               |
| `Ctrl+I`       | Import JSON                        |
| `Ctrl+Shift+S` | Export JSON                        |
| `Ctrl+Shift+M` | Export current project to Markdown |
| `F5`           | Refresh view                       |
| `F1`           | Open help                          |
| `Ctrl+/`       | Show keyboard shortcuts dialog     |
| `Ctrl+A`       | Open about                         |
| `Ctrl+Q`       | Exit application                   |

## Data storage

| Item                             | Path                                     |
|----------------------------------|------------------------------------------|
| Projects, tasks, subtasks, ideas | `~/.smart_project_manager/projects.json` |

Format notes:

* Top-level keys: `projects`, `tasks`, `subtasks`, `ideas`. All are objects keyed by id
* `projects` entries may contain `link` and `author`. Both are optional, `author` is limited to 50 characters
* `subtasks` entries contain `id`, `title`, `priority`, `completed`, `task_id`, `project_id` and timestamps
* Files with `labels` on tasks load correctly, the field is ignored
* Files with `task_order` on projects load correctly, the field is ignored. Manual ordering is not supported
* Files without `author` load correctly, the author is `null` and the UI shows `Author: Not specified`
* Files without an `ideas` key load correctly, the ideas list starts empty
* Export no longer writes `labels` or `task_order`

## License

BSD 3-Clause License. See [LICENSE](LICENSE).

Copyright (c) 2026, Alexander Suvorov. All rights reserved.

## Disclaimer

The software is provided "AS IS", without warranty. You assume all risks.

Full terms: [DISCLAIMER.md](https://github.com/smartlegionlab/smart-project-manager/blob/master/DISCLAIMER.md)
