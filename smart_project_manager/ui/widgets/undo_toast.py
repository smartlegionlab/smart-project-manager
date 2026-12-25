# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton
)

from smart_project_manager.ui import theme


class UndoToast(QFrame):
    undo_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("undoToast")
        self.setStyleSheet(f"""
            QFrame#undoToast {{
                background-color: {theme.SURFACE_RAISED};
                border: 1px solid {theme.BORDER_STRONG};
                border-radius: 6px;
            }}
        """)
        self.setVisible(False)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 8, 10, 8)
        layout.setSpacing(12)

        self.message_label = QLabel("")
        self.message_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT}; font-size: 12px; background: transparent; }}"
        )
        layout.addWidget(self.message_label)

        self.undo_button = QPushButton("Undo")
        self.undo_button.setCursor(Qt.PointingHandCursor)
        self.undo_button.setFlat(True)
        self.undo_button.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {theme.ACCENT};
                border: none;
                font-size: 12px;
                font-weight: bold;
                padding: 2px 6px;
            }}
            QPushButton:hover {{
                color: {theme.ACCENT_HOVER};
            }}
        """)
        self.undo_button.clicked.connect(self._on_undo)
        layout.addWidget(self.undo_button)

        self.close_button = QPushButton("x")
        self.close_button.setCursor(Qt.PointingHandCursor)
        self.close_button.setFlat(True)
        self.close_button.setFixedSize(20, 20)
        self.close_button.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {theme.TEXT_MUTED};
                border: none;
                font-size: 11px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                color: {theme.TEXT};
            }}
        """)
        self.close_button.clicked.connect(self.hide)
        layout.addWidget(self.close_button)

        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self.hide)

    def show_message(self, text: str, timeout_ms: int = 8000):
        self.message_label.setText(text)
        self.adjustSize()
        self.reposition()
        self.show()
        self.raise_()
        self._timer.start(timeout_ms)

    def reposition(self):
        parent = self.parentWidget()
        if not parent:
            return
        x = max(0, (parent.width() - self.width()) // 2)
        y = max(0, parent.height() - self.height() - 46)
        self.move(x, y)

    def _on_undo(self):
        self.hide()
        self._timer.stop()
        self.undo_clicked.emit()

    def hideEvent(self, event):
        self._timer.stop()
        super().hideEvent(event)
