"""JSON persistence layer for HashStore."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from hashstore.hash_table import HashTable


class JsonStorage:
    """Saves and loads a HashTable using a JSON file."""

    def __init__(self, path: str | Path = "database.json") -> None:
        self.path = Path(path)

    def save(self, table: HashTable) -> None:
        """Saves the current table state to disk."""

        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as file:
            json.dump(table.to_dict(), file, ensure_ascii=False, indent=2)

    def load(self) -> HashTable:
        """Loads the table state from disk, or returns an empty table."""

        if not self.path.exists():
            return HashTable()

        with self.path.open("r", encoding="utf-8") as file:
            data: Any = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid database file format")

        return HashTable.from_dict(data)
