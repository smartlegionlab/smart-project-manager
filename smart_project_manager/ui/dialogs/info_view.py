# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QFrame, QTextBrowser

from smart_project_manager.ui import theme


class InfoView(QTextBrowser):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setOpenExternalLinks(True)
        self.setOpenLinks(True)
        self.setFrameShape(QFrame.NoFrame)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setStyleSheet(f"""
            QTextBrowser {{
                background-color: transparent;
                border: none;
                color: {theme.TEXT_SECONDARY};
                selection-background-color: {theme.ACCENT};
                selection-color: #ffffff;
            }}
        """)
        self.document().setDocumentMargin(18)
        self.document().setDefaultStyleSheet(f"""
            body {{ color: {theme.TEXT_SECONDARY}; font-size: 12px; }}
            h2 {{ color: {theme.ACCENT}; font-size: 14px; font-weight: bold; }}
            h3 {{ color: {theme.ACCENT}; font-size: 12px; font-weight: bold; }}
            p {{ color: {theme.TEXT_SECONDARY}; }}
            li {{ color: {theme.TEXT_SECONDARY}; margin-bottom: 4px; }}
            code {{ color: {theme.SUCCESS}; font-family: Consolas, monospace; }}
            a {{ color: {theme.ACCENT}; text-decoration: none; }}
            td {{ padding: 2px 14px 2px 0; color: {theme.TEXT_SECONDARY}; }}
        """)

    def set_document_html(self, html: str):
        self.setHtml(
            f"<body style='color: {theme.TEXT_SECONDARY}; font-family: Arial; "
            f"font-size: 12px;'>{html}</body>"
        )
        self.verticalScrollBar().setValue(0)
