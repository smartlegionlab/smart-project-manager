# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import QSize, Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QListView, QListWidget, QListWidgetItem,
    QSizePolicy, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme
from smart_project_manager.ui.widgets import common


class SubtaskListWidget(QListWidget):
    subtask_selected = pyqtSignal(str)
    subtask_toggled = pyqtSignal(str)
    subtask_activated = pyqtSignal(str)
    subtask_edit_requested = pyqtSignal(str)
    subtask_delete_requested = pyqtSignal(str)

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

    def load_subtasks(self, subtasks):
        self.blockSignals(True)
        self.clear()

        if not subtasks:
            empty = QListWidgetItem()
            empty.setFlags(Qt.NoItemFlags)
            widget = QWidget()
            layout = QVBoxLayout(widget)
            layout.setContentsMargins(16, 20, 16, 20)
            empty_label = QLabel("No subtasks match this view.\nUse + Add or change the filter.")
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
            for subtask in subtasks:
                self._add_subtask_row(subtask)

        self.blockSignals(False)
        self._update_item_heights()

    def _add_subtask_row(self, subtask):
        widget = QWidget()
        widget.setObjectName("subtaskRow")
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(10, 8, 8, 8)
        layout.setSpacing(8)

        checkbox = common.make_checkbox(subtask.completed, "Toggle subtask completion")
        checkbox.clicked.connect(
            lambda checked, sid=subtask.id: self.subtask_toggled.emit(sid)
        )
        layout.addWidget(checkbox, 0, Qt.AlignTop)

        title_label = QLabel(subtask.title)
        title_style = (
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 12px; "
            f"text-decoration: line-through; background: transparent; }}"
            if subtask.completed else
            f"QLabel {{ color: {theme.TEXT}; font-size: 12px; background: transparent; }}"
        )
        title_label.setStyleSheet(title_style)
        title_label.setWordWrap(True)
        title_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        layout.addWidget(title_label, 1, Qt.AlignTop)

        priority_color = theme.PRIORITY_COLORS.get(subtask.priority, theme.TEXT_MUTED)
        if subtask.completed:
            priority_color = theme.TEXT_FAINT
        priority_label = common.make_meta_label(
            theme.PRIORITY_LABELS.get(subtask.priority, "").upper(),
            priority_color,
            10,
            True
        )
        layout.addWidget(priority_label, 0, Qt.AlignTop)

        menu_button = common.make_menu_button(
            [
                ("Edit Subtask", lambda checked=False, sid=subtask.id: self.subtask_edit_requested.emit(sid)),
                ("Delete Subtask", lambda checked=False, sid=subtask.id: self.subtask_delete_requested.emit(sid)),
            ],
            "Subtask actions"
        )
        layout.addWidget(menu_button, 0, Qt.AlignTop)

        item = QListWidgetItem()
        item.setData(Qt.UserRole, subtask.id)
        item.setSizeHint(widget.sizeHint())
        self.addItem(item)
        self.setItemWidget(item, widget)

        self._apply_row_style(widget, False)
        return item

    def _apply_row_style(self, widget, selected):
        widget.setStyleSheet(theme.row_style("subtaskRow", selected))

    def set_current_id(self, subtask_id):
        self.blockSignals(True)

        target_item = None
        for i in range(self.count()):
            item = self.item(i)
            if item.data(Qt.UserRole) == subtask_id:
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

    def get_current_subtask_id(self):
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

            subtask_id = current.data(Qt.UserRole)
            if subtask_id:
                self.subtask_selected.emit(subtask_id)

    def on_item_double_clicked(self, item):
        subtask_id = item.data(Qt.UserRole)
        if subtask_id:
            self.subtask_activated.emit(subtask_id)

    def keyPressEvent(self, event):
        item = self.currentItem()
        subtask_id = item.data(Qt.UserRole) if item else None
        if subtask_id:
            if event.key() == Qt.Key_Space:
                self.subtask_toggled.emit(subtask_id)
                event.accept()
                return
            if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                self.subtask_activated.emit(subtask_id)
                event.accept()
                return
            if event.key() == Qt.Key_Delete:
                self.subtask_delete_requested.emit(subtask_id)
                event.accept()
                return
        super().keyPressEvent(event)
