"""Persistent user memory management for DP Bot."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional


class UserMemory:
    """Store and retrieve user preferences using a JSON file."""

    def __init__(self, file_path: Optional[str] = None) -> None:
        self.file_path = Path(file_path or Path(__file__).resolve().parent / "data" / "users.json")
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.data: dict[str, Any] = self._load()

    def _load(self) -> dict[str, Any]:
        """Load memory data from disk if available."""
        if self.file_path.exists():
            try:
                return json.loads(self.file_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                return {}
        return {}

    def save(self) -> None:
        """Persist memory data to disk."""
        self.file_path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")

    def set(self, key: str, value: Any) -> None:
        """Store a value in memory."""
        self.data[key] = value
        self.save()

    def get(self, key: str, default: Optional[Any] = None) -> Any:
        """Retrieve a value from memory."""
        return self.data.get(key, default)

    def forget(self, key: str) -> None:
        """Remove a value from memory."""
        self.data.pop(key, None)
        self.save()
