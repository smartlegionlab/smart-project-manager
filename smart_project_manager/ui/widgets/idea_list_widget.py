# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from datetime import datetime

from PyQt5.QtWidgets import (
    QListWidget, QListWidgetItem, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QListView
)
from PyQt5.QtCore import Qt, QSize, pyqtSignal


class IdeaListWidget(QListWidget):
    idea_activated = pyqtSignal(str)
    idea_selected = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_list()
        self.currentItemChanged.connect(self.on_current_changed)
        self.itemDoubleClicked.connect(self.on_item_double_clicked)

    def setup_list(self):
        self.setStyleSheet("""
            QListWidget {
                background-color: #1c1f24;
                border: none;
                border-radius: 6px;
                padding: 4px;
                outline: 0;
            }
            QListWidget::item {
                background-color: transparent;
                border: none;
                padding: 0px;
                margin: 2px;
            }
            QListWidget::item:selected {
                background-color: transparent;
                border: none;
            }
            QListWidget::item:hover:!selected {
                background-color: transparent;
            }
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
        self._relayout_items()

    def _relayout_items(self):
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
                    item.setSizeHint(QSize(width, height + 4))
        self.scheduleDelayedItemsLayout()
        self.updateGeometries()

    def load_ideas(self, ideas):
        self.blockSignals(True)
        self.clear()

        if not ideas:
            empty = QListWidgetItem()
            empty.setFlags(Qt.NoItemFlags)
            widget = QWidget()
            layout = QVBoxLayout(widget)
            layout.setContentsMargins(16, 20, 16, 20)
            empty_label = QLabel("No ideas yet.\nClick + Add to capture one.")
            empty_label.setStyleSheet("color: #5a606b; font-size: 12px;")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setWordWrap(True)
            layout.addWidget(empty_label)
            empty.setSizeHint(widget.sizeHint())
            self.addItem(empty)
            self.setItemWidget(empty, widget)
        else:
            for idea in ideas:
                self._add_idea_row(idea)

        self.blockSignals(False)
        self._relayout_items()

    def _format_created_at(self, created_at: str) -> str:
        if not created_at:
            return ""
        try:
            dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
            return dt.strftime("%d %b %Y")
        except Exception:
            try:
                return created_at[:10]
            except Exception:
                return ""

    def _add_idea_row(self, idea):
        widget = QWidget()
        widget.setObjectName("ideaRow")
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(12, 8, 12, 10)
        layout.setSpacing(4)

        text_label = QLabel(idea.text)
        text_label.setStyleSheet(
            "QLabel { color: #ffffff; font-size: 12px; background: transparent; }"
        )
        text_label.setWordWrap(True)
        layout.addWidget(text_label)

        created_text = self._format_created_at(idea.created_at)
        if created_text:
            bottom_line = QHBoxLayout()
            bottom_line.setSpacing(6)

            dot = QLabel()
            dot.setFixedSize(6, 6)
            dot.setStyleSheet("QLabel { background-color: #ffd166; border-radius: 3px; }")
            bottom_line.addWidget(dot, 0, Qt.AlignVCenter)

            date_label = QLabel(created_text)
            date_label.setStyleSheet(
                "QLabel { color: #8b94a3; font-size: 10px; font-style: italic; "
                "background: transparent; }"
            )
            bottom_line.addWidget(date_label, 0, Qt.AlignVCenter)
            bottom_line.addStretch()

            layout.addLayout(bottom_line)

        if created_text:
            widget.setToolTip(f"{idea.text}\nCreated: {created_text}")
        else:
            widget.setToolTip(idea.text)

        item = QListWidgetItem()
        item.setData(Qt.UserRole, idea.id)
        item.setSizeHint(widget.sizeHint())
        self.addItem(item)
        self.setItemWidget(item, widget)

        self._apply_row_style(widget, False)
        return item

    def _apply_row_style(self, widget, selected):
        if selected:
            widget.setStyleSheet("""
                QWidget#ideaRow {
                    background-color: #2a6fb0;
                    border-radius: 4px;
                }
            """)
        else:
            widget.setStyleSheet("""
                QWidget#ideaRow {
                    background-color: transparent;
                    border-radius: 4px;
                }
                QWidget#ideaRow:hover {
                    background-color: #23262c;
                }
            """)

    def set_current_id(self, idea_id):
        self.blockSignals(True)

        target_item = None
        for i in range(self.count()):
            item = self.item(i)
            if item.data(Qt.UserRole) == idea_id:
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

    def get_current_idea_id(self):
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

            idea_id = current.data(Qt.UserRole)
            if idea_id:
                self.idea_selected.emit(idea_id)

    def on_item_double_clicked(self, item):
        idea_id = item.data(Qt.UserRole)
        if idea_id:
            self.idea_activated.emit(idea_id)
