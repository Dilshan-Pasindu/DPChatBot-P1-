"""Conversation history persistence for DP Bot."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Optional


class ConversationHistory:
    """Append chat records to a text file for persistence."""

    def __init__(self, file_path: Optional[str] = None) -> None:
        self.file_path = Path(file_path or Path(__file__).resolve().parent / "data" / "chat_history.txt")
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self.file_path.write_text("", encoding="utf-8")

    def record(self, user_message: str, bot_response: str) -> None:
        """Write a conversation entry to disk."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] User: {user_message}\n[{timestamp}] Bot: {bot_response}\n\n"
        with self.file_path.open("a", encoding="utf-8") as handle:
            handle.write(entry)
