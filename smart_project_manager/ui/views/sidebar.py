# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from typing import Dict, List

from PyQt5.QtCore import QSize, Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QButtonGroup, QHBoxLayout, QLabel, QListView, QListWidget,
    QListWidgetItem, QPushButton, QSizePolicy, QVBoxLayout, QWidget
)

from smart_project_manager.ui import theme


class SidebarProjectList(QListWidget):
    project_selected = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(f"""
            QListWidget {{
                background: transparent;
                border: none;
                outline: 0;
                padding: 0px;
            }}
            QListWidget::item {{
                background: transparent;
                border: none;
                padding: 0px;
                margin: 1px 0px;
            }}
            QListWidget::item:selected {{
                background: transparent;
                border: none;
            }}
            QListWidget::item:hover:!selected {{
                background: transparent;
            }}
        """)
        self.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setResizeMode(QListView.Adjust)
        self.setSpacing(1)
        self.currentItemChanged.connect(self._on_current_changed)

    def set_projects(
            self,
            projects: List,
            active_counts: Dict[str, int],
            overdue_counts: Dict[str, int],
            current_id: str = None
    ):
        self.blockSignals(True)
        self.clear()

        for project in projects:
            widget = QWidget()
            widget.setObjectName("sidebarProjectRow")
            widget.setCursor(Qt.PointingHandCursor)
            layout = QVBoxLayout(widget)
            layout.setContentsMargins(10, 6, 10, 6)
            layout.setSpacing(1)

            name_label = QLabel(project.name)
            name_label.setStyleSheet(
                f"QLabel {{ color: {theme.TEXT}; font-size: 12px; font-weight: bold; "
                f"background: transparent; }}"
            )
            name_label.setWordWrap(True)
            name_label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
            layout.addWidget(name_label)

            active = active_counts.get(project.id, 0)
            overdue = overdue_counts.get(project.id, 0)
            meta_parts = [f"{active} active"]
            if overdue:
                meta_parts.append(f"{overdue} overdue")
            meta_label = QLabel("   ".join(meta_parts))
            meta_color = theme.DANGER if overdue else theme.TEXT_MUTED
            meta_label.setStyleSheet(
                f"QLabel {{ color: {meta_color}; font-size: 10px; "
                f"background: transparent; }}"
            )
            layout.addWidget(meta_label)

            item = QListWidgetItem()
            item.setData(Qt.UserRole, project.id)
            item.setSizeHint(QSize(0, widget.sizeHint().height()))
            self.addItem(item)
            self.setItemWidget(item, widget)
            self._apply_row_style(widget, False)

        if not projects:
            item = QListWidgetItem()
            item.setFlags(Qt.NoItemFlags)
            widget = QWidget()
            layout = QVBoxLayout(widget)
            layout.setContentsMargins(10, 12, 10, 12)
            label = QLabel("No projects yet")
            label.setStyleSheet(
                f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 11px; "
                f"background: transparent; }}"
            )
            layout.addWidget(label)
            item.setSizeHint(widget.sizeHint())
            self.addItem(item)
            self.setItemWidget(item, widget)

        self.blockSignals(False)
        self.set_current_id(current_id)

    def set_current_id(self, project_id: str = None):
        self.blockSignals(True)
        target_item = None
        for i in range(self.count()):
            item = self.item(i)
            if item.data(Qt.UserRole) == project_id:
                target_item = item
                break

        if target_item is not None:
            self.setCurrentItem(target_item)
            self.scrollToItem(target_item)
        else:
            self.clearSelection()

        for i in range(self.count()):
            widget = self.itemWidget(self.item(i))
            if widget:
                self._apply_row_style(widget, self.item(i) is target_item)

        self.blockSignals(False)

    def _apply_row_style(self, widget, selected):
        widget.setStyleSheet(theme.row_style("sidebarProjectRow", selected))

    def _on_current_changed(self, current, previous):
        if previous is not None:
            prev_widget = self.itemWidget(previous)
            if prev_widget:
                self._apply_row_style(prev_widget, False)

        if current is not None:
            cur_widget = self.itemWidget(current)
            if cur_widget:
                self._apply_row_style(cur_widget, True)
            project_id = current.data(Qt.UserRole)
            if project_id:
                self.project_selected.emit(project_id)


class Sidebar(QWidget):
    overview_requested = pyqtSignal()
    ideas_requested = pyqtSignal()
    project_requested = pyqtSignal(str)
    new_project_requested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumWidth(200)
        self.setMaximumWidth(340)
        self.setStyleSheet(f"""
            QWidget#sidebar {{
                background-color: {theme.SURFACE};
                border-right: 1px solid {theme.BORDER};
            }}
        """)
        self.setObjectName("sidebar")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 14, 10, 10)
        layout.setSpacing(6)

        brand = QLabel("SMART PROJECT MANAGER")
        brand.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 9px; font-weight: bold; "
            f"background: transparent; }}"
        )
        layout.addWidget(brand)
        layout.addSpacing(8)

        self._nav_group = QButtonGroup(self)
        self._nav_group.setExclusive(True)

        self.btn_overview = self._make_nav_button("Overview")
        self.btn_overview.clicked.connect(self.overview_requested)
        layout.addWidget(self.btn_overview)

        self.btn_ideas = self._make_nav_button("Ideas")
        self.btn_ideas.clicked.connect(self.ideas_requested)
        layout.addWidget(self.btn_ideas)

        layout.addSpacing(12)

        projects_header = QHBoxLayout()
        projects_header.setContentsMargins(2, 0, 2, 0)
        projects_header.setSpacing(6)
        self.projects_label = QLabel("PROJECTS")
        self.projects_label.setStyleSheet(
            f"QLabel {{ color: {theme.TEXT_FAINT}; font-size: 9px; font-weight: bold; "
            f"background: transparent; }}"
        )
        projects_header.addWidget(self.projects_label)
        projects_header.addStretch()

        self.btn_new_project = QPushButton("+ Project")
        self.btn_new_project.setCursor(Qt.PointingHandCursor)
        self.btn_new_project.setMinimumWidth(66)
        self.btn_new_project.setFixedHeight(22)
        self.btn_new_project.setToolTip("New project")
        self.btn_new_project.setStyleSheet(f"""
            QPushButton {{
                background-color: {theme.SUCCESS};
                color: #ffffff;
                border: none;
                border-radius: 4px;
                padding: 0px 8px;
                font-size: 10px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {theme.SUCCESS_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {theme.BORDER};
            }}
        """)
        self.btn_new_project.clicked.connect(self.new_project_requested)
        projects_header.addWidget(self.btn_new_project)
        layout.addLayout(projects_header)

        self.project_list = SidebarProjectList(self)
        self.project_list.project_selected.connect(self.project_requested)
        layout.addWidget(self.project_list, 1)

    def _make_nav_button(self, text: str) -> QPushButton:
        button = QPushButton(text)
        button.setCheckable(True)
        button.setCursor(Qt.PointingHandCursor)
        button.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {theme.TEXT_SECONDARY};
                border: none;
                border-radius: 4px;
                padding: 7px 10px;
                text-align: left;
                font-size: 12px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {theme.SURFACE_RAISED};
                color: {theme.TEXT};
            }}
            QPushButton:checked {{
                background-color: {theme.ACCENT_SOFT};
                color: {theme.ACCENT};
            }}
        """)
        self._nav_group.addButton(button)
        return button

    def set_counts(self, project_count: int, idea_count: int):
        self.projects_label.setText(f"PROJECTS  ({project_count})")
        self.btn_ideas.setText(f"Ideas  ({idea_count})")

    def set_projects(self, projects, active_counts, overdue_counts, current_id=None):
        self.project_list.set_projects(
            projects, active_counts, overdue_counts, current_id
        )

    def set_active(self, section: str, project_id: str = None):
        self.btn_overview.blockSignals(True)
        self.btn_ideas.blockSignals(True)
        self.btn_overview.setChecked(section == "overview")
        self.btn_ideas.setChecked(section == "ideas")
        self.btn_overview.blockSignals(False)
        self.btn_ideas.blockSignals(False)

        if section == "project":
            self.project_list.set_current_id(project_id)
        else:
            self.project_list.set_current_id(None)
