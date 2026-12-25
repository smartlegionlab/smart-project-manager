# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import QSize, Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QListView, QListWidget, QListWidgetItem,
    QProgressBar, QSizePolicy, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme
from smart_project_manager.ui.widgets import common


class TaskListWidget(QListWidget):
    task_selected = pyqtSignal(str)
    task_toggled = pyqtSignal(str)
    task_activated = pyqtSignal(str)
    task_edit_requested = pyqtSignal(str)
    task_delete_requested = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.manager = None
        self.setup_list()
        self.currentItemChanged.connect(self.on_current_changed)
        self.itemDoubleClicked.connect(self.on_item_double_clicked)

    def setup_list(self):
        self.setStyleSheet(f"""
            QListWidget {{
                background-color: {theme.SURFACE};
                border: none;
                border-radius: 6px;
                padding: 4px;
                outline: 0;
            }}
            QListWidget::item {{
                background-color: transparent;
                border: none;
                padding: 0px;
                margin: 1px 0px;
            }}
            QListWidget::item:selected {{
                background-color: transparent;
                border: none;
            }}
            QListWidget::item:hover:!selected {{
                background-color: transparent;
            }}
        """)
        self.setUniformItemSizes(False)
        self.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setResizeMode(QListView.Adjust)
        self.setWordWrap(True)
        self.setSpacing(2)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._update_item_heights()

    def _update_item_heights(self):
        width = self.viewport().width() - 8
        if width <= 0:
            return
        for i in range(self.count()):
            item = self.item(i)
            widget = self.itemWidget(item)
            if widget:
                widget.setFixedWidth(width)
                height = widget.heightForWidth(width)
                if height > 0:
                    item.setSizeHint(QSize(width, height))
        self.doItemsLayout()

    def load_tasks(self, tasks):
        self.blockSignals(True)
        self.clear()

        if not tasks:
            empty = QListWidgetItem()
            empty.setFlags(Qt.NoItemFlags)
            widget = QWidget()
            layout = QVBoxLayout(widget)
            layout.setContentsMargins(16, 20, 16, 20)
            empty_label = QLabel("No tasks match this view.\nUse + Add or change the filter.")
            empty_label.setStyleSheet(
                f"color: {theme.TEXT_FAINT}; font-size: 12px; background: transparent;"
            )
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setWordWrap(True)
            layout.addWidget(empty_label)
            empty.setSizeHint(widget.sizeHint())
            self.addItem(empty)
            self.setItemWidget(empty, widget)
        else:
            for task in tasks:
                self._add_task_row(task)

        self.blockSignals(False)
        self._update_item_heights()

    def _add_task_row(self, task):
        widget = QWidget()
        widget.setObjectName("taskRow")
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 7, 8, 7)
        layout.setSpacing(3)

        top_line = QHBoxLayout()
        top_line.setSpacing(8)

        checkbox = common.make_checkbox(task.completed, "Toggle task completion")
        checkbox.clicked.connect(
            lambda checked, tid=task.id: self.task_toggled.emit(tid)
        )
        top_line.addWidget(checkbox, 0, Qt.AlignTop)

        title_label = QLabel(task.title)
        title_style = (
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 12px; font-weight: bold; "
            f"text-decoration: line-through; background: transparent; }}"
            if task.completed else
            f"QLabel {{ color: {theme.TEXT}; font-size: 12px; font-weight: bold; "
            f"background: transparent; }}"
        )
        title_label.setStyleSheet(title_style)
        title_label.setWordWrap(True)
        title_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        top_line.addWidget(title_label, 1)

        priority_color = theme.PRIORITY_COLORS.get(task.priority, theme.TEXT_MUTED)
        if task.completed:
            priority_color = theme.TEXT_FAINT
        priority_label = common.make_meta_label(
            theme.PRIORITY_LABELS.get(task.priority, "").upper(),
            priority_color,
            10,
            True
        )
        top_line.addWidget(priority_label, 0, Qt.AlignTop)

        menu_button = common.make_menu_button(
            [
                ("Edit Task", lambda checked=False, tid=task.id: self.task_edit_requested.emit(tid)),
                ("Delete Task", lambda checked=False, tid=task.id: self.task_delete_requested.emit(tid)),
            ],
            "Task actions"
        )
        top_line.addWidget(menu_button, 0, Qt.AlignTop)

        layout.addLayout(top_line)

        bottom_line = QHBoxLayout()
        bottom_line.setContentsMargins(24, 0, 0, 0)
        bottom_line.setSpacing(10)
        has_meta = False

        if self.manager:
            subtasks = self.manager.get_subtasks_by_task(task.id)
            total = len(subtasks)
            if total:
                completed = sum(1 for subtask in subtasks if subtask.completed)
                progress_label = common.make_meta_label(
                    f"{completed}/{total}", theme.ACCENT, 11, True
                )
                bottom_line.addWidget(progress_label)

                bar = QProgressBar()
                bar.setTextVisible(False)
                bar.setFixedSize(48, 4)
                bar.setRange(0, total)
                bar.setValue(completed)
                bar.setStyleSheet(theme.progress_bar_style(theme.ACCENT))
                bottom_line.addWidget(bar, 0, Qt.AlignVCenter)
                has_meta = True

        due = common.describe_due(task.due_date, task.completed)
        if due:
            due_text, due_color = due
            due_label = common.make_meta_label(
                due_text, due_color, 11, due_text.startswith("Overdue")
            )
            bottom_line.addWidget(due_label)
            has_meta = True

        if has_meta:
            bottom_line.addStretch()
            layout.addLayout(bottom_line)

        if task.description:
            widget.setToolTip(task.description)

        item = QListWidgetItem()
        item.setData(Qt.UserRole, task.id)
        item.setSizeHint(widget.sizeHint())
        self.addItem(item)
        self.setItemWidget(item, widget)

        self._apply_row_style(widget, False)
        return item

    def _apply_row_style(self, widget, selected):
        widget.setStyleSheet(theme.row_style("taskRow", selected))

    def set_current_id(self, task_id):
        self.blockSignals(True)

        target_item = None
        for i in range(self.count()):
            item = self.item(i)
            if item.data(Qt.UserRole) == task_id:
                target_item = item
                break

        if target_item is not None:
            self.setCurrentItem(target_item)
            for i in range(self.count()):
                widget = self.itemWidget(self.item(i))
                if widget:
                    self._apply_row_style(widget, self.item(i) is target_item)
        else:
            self.clearSelection()

        self.blockSignals(False)

    def get_current_task_id(self):
        item = self.currentItem()
        if item:
            return item.data(Qt.UserRole)
        return None

    def on_current_changed(self, current, previous):
        if previous is not None:
            prev_widget = self.itemWidget(previous)
            if prev_widget:
                self._apply_row_style(prev_widget, False)

        if current is not None:
            cur_widget = self.itemWidget(current)
            if cur_widget:
                self._apply_row_style(cur_widget, True)

            task_id = current.data(Qt.UserRole)
            if task_id:
                self.task_selected.emit(task_id)

    def on_item_double_clicked(self, item):
        task_id = item.data(Qt.UserRole)
        if task_id:
            self.task_activated.emit(task_id)

    def keyPressEvent(self, event):
        item = self.currentItem()
        task_id = item.data(Qt.UserRole) if item else None
        if task_id:
            if event.key() == Qt.Key_Space:
                self.task_toggled.emit(task_id)
                event.accept()
                return
            if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                self.task_activated.emit(task_id)
                event.accept()
                return
            if event.key() == Qt.Key_Delete:
                self.task_delete_requested.emit(task_id)
                event.accept()
                return
        super().keyPressEvent(event)
