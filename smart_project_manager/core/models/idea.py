# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from typing import Dict, Optional
from dataclasses import dataclass

from smart_project_manager.core.utils import generate_id, format_datetime


@dataclass
class Idea:
    id: str
    text: str
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

    def __init__(self, text: str, id: Optional[str] = None):
        self.id = id or generate_id()
        self.text = text
        self.created_at = format_datetime()
        self.updated_at = self.created_at

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.updated_at = format_datetime()

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "text": self.text,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Idea':
        idea = cls(
            id=data.get('id') or generate_id(),
            text=data.get('text', '')
        )
        idea.created_at = data.get('created_at') or idea.created_at
        idea.updated_at = data.get('updated_at') or idea.created_at
        return idea
