# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from datetime import datetime

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QProgressBar,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme


class ProjectProgressWidget(QFrame):
    details_toggled = pyqtSignal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("projectCard")
        self.setStyleSheet(f"""
            QFrame#projectCard {{
                background-color: {theme.SURFACE};
                border: none;
                border-radius: 6px;
            }}
        """)
        self.setup_ui()
        self.show_empty()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.setContentsMargins(16, 12, 16, 12)

        top_line = QHBoxLayout()
        top_line.setSpacing(8)

        self.project_name_label = QLabel("No project selected")
        self.project_name_label.setStyleSheet(
            f"QLabel {{ font-size: 17px; font-weight: bold; color: {theme.TEXT}; "
            f"background: transparent; }}"
        )
        self.project_name_label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.project_name_label.setMinimumWidth(0)
        self.project_name_label.setWordWrap(True)
        top_line.addWidget(self.project_name_label, 1)

        self.project_status_badge = QLabel("")
        self.project_status_badge.setAlignment(Qt.AlignCenter)
        self.project_status_badge.setStyleSheet(theme.badge_style(theme.BORDER_STRONG))
        top_line.addWidget(self.project_status_badge, 0, Qt.AlignTop)

        self.btn_edit_project = self._make_button("Edit", "warning")
        top_line.addWidget(self.btn_edit_project, 0, Qt.AlignTop)

        self.btn_delete_project = self._make_button("Delete", "danger")
        top_line.addWidget(self.btn_delete_project, 0, Qt.AlignTop)

        self.btn_details = self._make_button("Details", "neutral")
        self.btn_details.setCheckable(True)
        self.btn_details.toggled.connect(self._on_details_toggled)
        top_line.addWidget(self.btn_details, 0, Qt.AlignTop)

        layout.addLayout(top_line)

        progress_line = QHBoxLayout()
        progress_line.setSpacing(10)

        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(6)
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setStyleSheet(theme.progress_bar_style(theme.SUCCESS))
        self.progress_bar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        progress_line.addWidget(self.progress_bar, 1)

        self.project_progress_label = QLabel("0%")
        self.project_progress_label.setStyleSheet(
            f"QLabel {{ color: {theme.SUCCESS}; font-size: 12px; font-weight: bold; "
            f"background: transparent; }}"
        )
        self.project_progress_label.setFixedWidth(38)
        progress_line.addWidget(self.project_progress_label)

        self.project_counts_label = QLabel("")
        self.project_counts_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_MUTED}; font-size: 11px; background: transparent; }}"
        )
        progress_line.addWidget(self.project_counts_label)

        layout.addLayout(progress_line)

        self.details_panel = QWidget()
        self.details_panel.setVisible(False)
        details_layout = QGridLayout(self.details_panel)
        details_layout.setContentsMargins(0, 6, 0, 0)
        details_layout.setHorizontalSpacing(16)
        details_layout.setVerticalSpacing(4)
        details_layout.setColumnStretch(1, 1)
        details_layout.setColumnStretch(3, 1)

        self.project_author_label = self._make_detail_value("")
        self.project_link_label = self._make_detail_value("")
        self.project_link_label.setOpenExternalLinks(True)
        self.project_link_label.setTextFormat(Qt.RichText)
        self.project_link_label.setTextInteractionFlags(Qt.TextBrowserInteraction)
        self.project_created_label = self._make_detail_value("--")
        self.project_updated_label = self._make_detail_value("--")

        details_layout.addWidget(self._make_detail_title("AUTHOR"), 0, 0)
        details_layout.addWidget(self.project_author_label, 0, 1)
        details_layout.addWidget(self._make_detail_title("LINK"), 0, 2)
        details_layout.addWidget(self.project_link_label, 0, 3)
        details_layout.addWidget(self._make_detail_title("CREATED"), 1, 0)
        details_layout.addWidget(self.project_created_label, 1, 1)
        details_layout.addWidget(self._make_detail_title("UPDATED"), 1, 2)
        details_layout.addWidget(self.project_updated_label, 1, 3)

        details_layout.addWidget(self._make_detail_title("DESCRIPTION"), 2, 0)
        self.project_description_label = self._make_detail_value("")
        self.project_description_label.setWordWrap(True)
        details_layout.addWidget(self.project_description_label, 2, 1, 1, 3)

        layout.addWidget(self.details_panel)

    def _make_button(self, text: str, role: str) -> QPushButton:
        button = QPushButton(text)
        button.setCursor(Qt.PointingHandCursor)
        button.setFlat(True)
        button.setStyleSheet(theme.flat_button_style(role))
        return button

    def _make_detail_title(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 9px; font-weight: bold; "
            f"background: transparent; }}"
        )
        label.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        return label

    def _make_detail_value(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_SECONDARY}; font-size: 11px; "
            f"background: transparent; }}"
        )
        label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        label.setMinimumWidth(0)
        return label

    def _on_details_toggled(self, visible: bool):
        self.details_panel.setVisible(visible)
        self.btn_details.setText("Hide details" if visible else "Details")
        self.details_toggled.emit(visible)

    def set_details_visible(self, visible: bool):
        self.btn_details.blockSignals(True)
        self.btn_details.setChecked(visible)
        self.btn_details.blockSignals(False)
        self.btn_details.setText("Hide details" if visible else "Details")
        self.details_panel.setVisible(visible)

    def is_details_visible(self) -> bool:
        return self.details_panel.isVisible()

    def _format_link_html(self, link: str) -> str:
        display = link
        if len(display) > 60:
            display = display[:57] + "..."
        return (
            f"<a href='{link}' style='color: {theme.ACCENT}; text-decoration: none;'>"
            f"{display}</a>"
        )

    def _format_date(self, date_str: str) -> str:
        if not date_str:
            return "--"
        try:
            dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            return dt.strftime("%d %b %Y")
        except (ValueError, TypeError):
            try:
                return date_str[:10]
            except TypeError:
                return "--"

    def show_empty(self):
        self.project_name_label.setText("No project selected")
        self.project_name_label.setStyleSheet(
            f"QLabel {{ font-size: 17px; font-weight: bold; color: {theme.TEXT_FAINT}; "
            f"background: transparent; }}"
        )
        self.project_status_badge.setText("")
        self.project_status_badge.setStyleSheet(theme.badge_style("transparent"))
        self.project_progress_label.setText("0%")
        self.project_counts_label.setText("Select a project to see its summary")
        self.progress_bar.setValue(0)
        self.project_author_label.setText("--")
        self.project_link_label.setText("--")
        self.project_created_label.setText("--")
        self.project_updated_label.setText("--")
        self.project_description_label.setText("")
        self.btn_edit_project.setEnabled(False)
        self.btn_delete_project.setEnabled(False)
        self.btn_details.setEnabled(False)
        self.set_details_visible(False)

    def update_progress(self, project, manager):
        if not project:
            self.show_empty()
            return

        self.btn_edit_project.setEnabled(True)
        self.btn_delete_project.setEnabled(True)
        self.btn_details.setEnabled(True)

        self.project_name_label.setText(project.name)
        self.project_name_label.setStyleSheet(
            f"QLabel {{ font-size: 17px; font-weight: bold; color: {theme.TEXT}; "
            f"background: transparent; }}"
        )

        self.project_author_label.setText(project.author or "Not specified")
        if project.link:
            self.project_link_label.setText(self._format_link_html(project.link))
            self.project_link_label.setToolTip(project.link)
        else:
            self.project_link_label.setText("Not specified")

        self.project_created_label.setText(self._format_date(project.created_at))
        self.project_updated_label.setText(self._format_date(project.updated_at))
        self.project_description_label.setText(project.description or "No description")

        tasks = manager.get_tasks_by_project(project.id)
        total_tasks = len(tasks)
        completed_tasks = sum(1 for task in tasks if task.completed)

        total_subtasks = 0
        completed_subtasks = 0
        for task in tasks:
            subtasks = manager.get_subtasks_by_task(task.id)
            total_subtasks += len(subtasks)
            completed_subtasks += sum(1 for subtask in subtasks if subtask.completed)

        progress = manager.get_project_progress(project.id)
        self.progress_bar.setValue(int(round(progress)))
        self.project_progress_label.setText(f"{progress:.0f}%")
        self.project_counts_label.setText(
            f"{completed_tasks}/{total_tasks} tasks   |   "
            f"{completed_subtasks}/{total_subtasks} subtasks"
        )

        if progress == 100:
            status_text = "Completed"
        elif progress > 70:
            status_text = "In Progress"
        elif progress > 30:
            status_text = "Active"
        elif progress > 0:
            status_text = "Started"
        else:
            status_text = "Not Started"

        self.project_status_badge.setText(status_text)
        self.project_status_badge.setStyleSheet(
            theme.badge_style(theme.PROJECT_STATUS_COLORS[status_text])
        )
