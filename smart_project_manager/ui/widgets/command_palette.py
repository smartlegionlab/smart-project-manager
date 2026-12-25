# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from typing import Dict, List

from PyQt5.QtCore import QEvent, QSize, Qt
from PyQt5.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme


class CommandPalette(QDialog):
    def __init__(self, parent=None, items: List[Dict] = None):
        super().__init__(parent)
        self.items = items or []
        self.selected_key = None

        self.setWindowTitle("Command Palette")
        self.setModal(True)
        self.resize(680, 480)

        self.setStyleSheet(f"""
            QDialog {{
                background-color: {theme.BACKGROUND};
            }}
            QListWidget {{
                background-color: {theme.SURFACE};
                border: 1px solid {theme.BORDER};
                border-radius: 6px;
                padding: 4px;
                outline: 0;
            }}
            QListWidget::item {{
                background: transparent;
                border-radius: 4px;
                margin: 1px 0px;
            }}
            QListWidget::item:selected {{
                background-color: {theme.ACCENT_SOFT};
            }}
            QListWidget::item:hover {{
                background-color: {theme.SURFACE_RAISED};
            }}
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(8)

        self.input = QLineEdit()
        self.input.setPlaceholderText(
            "Search projects, tasks, subtasks and ideas, or type a command..."
        )
        self.input.setClearButtonEnabled(True)
        self.input.installEventFilter(self)
        self.input.returnPressed.connect(self._choose_current)
        self.input.textChanged.connect(self._apply_filter)
        layout.addWidget(self.input)

        self.list = QListWidget()
        self.list.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.list.itemActivated.connect(self._choose_item)
        self.list.itemClicked.connect(self._choose_item)
        layout.addWidget(self.list, 1)

        hint = QLabel("Enter to open   |   Up/Down to navigate   |   Esc to close")
        hint.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 11px; background: transparent; }}"
        )
        layout.addWidget(hint)

        self._apply_filter("")
        self.input.setFocus()

    def eventFilter(self, obj, event):
        if obj is self.input and event.type() == QEvent.KeyPress:
            key = event.key()
            if key == Qt.Key_Down:
                self._move_selection(1)
                return True
            if key == Qt.Key_Up:
                self._move_selection(-1)
                return True
        return super().eventFilter(obj, event)

    def _move_selection(self, delta: int):
        count = self.list.count()
        if count == 0:
            return
        row = self.list.currentRow()
        row = (row + delta) % count
        self.list.setCurrentRow(row)

    def _apply_filter(self, text: str):
        query = text.strip().lower()
        self.list.clear()

        for item in self.items:
            haystack = " ".join(
                str(item.get(key, "")) for key in ("title", "detail", "group")
            ).lower()
            if query and query not in haystack:
                continue

            list_item = QListWidgetItem()
            list_item.setData(Qt.UserRole, item.get("key"))
            list_item.setSizeHint(self._row_size())
            self.list.addItem(list_item)
            self.list.setItemWidget(list_item, self._make_row(item))

        if self.list.count() > 0:
            self.list.setCurrentRow(0)

    def _row_size(self):
        return QSize(600, 46)

    def _make_row(self, item: Dict) -> QWidget:
        row = QWidget()
        row.setStyleSheet("background: transparent;")
        layout = QHBoxLayout(row)
        layout.setContentsMargins(10, 6, 10, 6)
        layout.setSpacing(10)

        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(0, 0, 0, 0)
        text_layout.setSpacing(1)

        title = QLabel(item.get("title", ""))
        title.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 12px; font-weight: bold; "
            f"background: transparent; }}"
        )
        text_layout.addWidget(title)

        detail = item.get("detail", "")
        if detail:
            detail_label = QLabel(detail)
            detail_label.setStyleSheet(
                f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 11px; "
                f"background: transparent; }}"
            )
            text_layout.addWidget(detail_label)

        layout.addLayout(text_layout, 1)

        group = item.get("group", "")
        if group:
            group_label = QLabel(group.upper())
            group_label.setStyleSheet(
                f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 9px; font-weight: bold; "
                f"background: transparent; }}"
            )
            layout.addWidget(group_label, 0, Qt.AlignVCenter)

        return row

    def _choose_current(self):
        item = self.list.currentItem()
        if item:
            self._choose_item(item)

    def _choose_item(self, item: QListWidgetItem):
        key = item.data(Qt.UserRole)
        if key:
            self.selected_key = key
            self.accept()
