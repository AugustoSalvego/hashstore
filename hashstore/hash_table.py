"""HashStore core Hash Table implementation.

This module contains the main data structure used by HashStore. The table uses
Separate Chaining to handle collisions and automatically resizes when the load
factor reaches the configured limit.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Entry:
    """Represents a key-value pair stored inside a bucket."""

    key: str
    value: Any


@dataclass
class OperationStats:
    """Stores diagnostic information about a single table operation."""

    comparisons: int = 0
    collisions_seen: int = 0
    bucket_index: int = 0


class HashTable:
    """Hash Table using Separate Chaining.

    Main operations:
    - put(key, value): inserts or updates a value.
    - get(key): finds a value by key.
    - delete(key): removes a key.
    - items(): returns all key-value pairs.

    Expected complexity, assuming a good key distribution:
    - Insertion: Theta(1) average case.
    - Search: Theta(1) average case.
    - Deletion: Theta(1) average case.
    - Worst case: O(n), when many keys fall into the same bucket.
    """

    def __init__(self, capacity: int = 16, load_factor_limit: float = 0.75) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be greater than zero")
        if load_factor_limit <= 0:
            raise ValueError("load_factor_limit must be greater than zero")

        self.capacity = capacity
        self.load_factor_limit = load_factor_limit
        self.buckets: list[list[Entry]] = [[] for _ in range(capacity)]
        self.size = 0
        self.total_collisions = 0
        self.rehash_count = 0

    def _hash(self, key: str) -> int:
        """Computes a simple polynomial hash for educational analysis."""

        hash_value = 0
        prime = 31
        for character in key:
            hash_value = (hash_value * prime + ord(character)) % self.capacity
        return hash_value

    def load_factor(self) -> float:
        """Returns the current load factor of the table."""

        return self.size / self.capacity

    def put(self, key: str, value: Any) -> OperationStats:
        """Inserts or updates a key-value pair."""

        self._validate_key(key)

        if self.load_factor() >= self.load_factor_limit:
            self._resize(self.capacity * 2)

        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]
        stats = OperationStats(bucket_index=bucket_index)

        if bucket:
            self.total_collisions += 1
            stats.collisions_seen = len(bucket)

        for entry in bucket:
            stats.comparisons += 1
            if entry.key == key:
                entry.value = value
                return stats

        bucket.append(Entry(key, value))
        self.size += 1
        return stats

    def get(self, key: str) -> tuple[Any | None, OperationStats]:
        """Finds and returns a value by key."""

        self._validate_key(key)

        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]
        stats = OperationStats(
            bucket_index=bucket_index,
            collisions_seen=max(0, len(bucket) - 1),
        )

        for entry in bucket:
            stats.comparisons += 1
            if entry.key == key:
                return entry.value, stats

        return None, stats

    def delete(self, key: str) -> tuple[bool, OperationStats]:
        """Deletes a key-value pair from the table."""

        self._validate_key(key)

        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]
        stats = OperationStats(
            bucket_index=bucket_index,
            collisions_seen=max(0, len(bucket) - 1),
        )

        for position, entry in enumerate(bucket):
            stats.comparisons += 1
            if entry.key == key:
                bucket.pop(position)
                self.size -= 1
                return True, stats

        return False, stats

    def items(self) -> list[tuple[str, Any]]:
        """Returns all key-value pairs stored in the table."""

        stored_items: list[tuple[str, Any]] = []
        for bucket in self.buckets:
            for entry in bucket:
                stored_items.append((entry.key, entry.value))
        return stored_items

    def bucket_distribution(self) -> list[int]:
        """Returns the number of records stored in each bucket."""

        return [len(bucket) for bucket in self.buckets]

    def metrics(self) -> dict[str, Any]:
        """Returns structural and performance metrics for the table."""

        distribution = self.bucket_distribution()
        used_buckets = sum(1 for bucket_size in distribution if bucket_size > 0)
        max_bucket_size = max(distribution) if distribution else 0

        return {
            "size": self.size,
            "capacity": self.capacity,
            "load_factor": self.load_factor(),
            "used_buckets": used_buckets,
            "empty_buckets": self.capacity - used_buckets,
            "max_bucket_size": max_bucket_size,
            "total_collisions": self.total_collisions,
            "rehash_count": self.rehash_count,
            "bucket_distribution": distribution,
        }

    def to_dict(self) -> dict[str, Any]:
        """Serializes the table to a dictionary."""

        return {
            "capacity": self.capacity,
            "load_factor_limit": self.load_factor_limit,
            "items": [{"key": key, "value": value} for key, value in self.items()],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "HashTable":
        """Creates a table from serialized data."""

        table = cls(
            capacity=int(data.get("capacity", 16)),
            load_factor_limit=float(data.get("load_factor_limit", 0.75)),
        )

        for item in data.get("items", []):
            table.put(str(item["key"]), item["value"])

        return table

    def _resize(self, new_capacity: int) -> None:
        """Resizes the table and rehashes all existing entries."""

        old_items = self.items()
        self.capacity = new_capacity
        self.buckets = [[] for _ in range(new_capacity)]
        self.size = 0
        self.rehash_count += 1

        previous_collision_count = self.total_collisions
        for key, value in old_items:
            self.put(key, value)
        self.total_collisions = previous_collision_count

    @staticmethod
    def _validate_key(key: str) -> None:
        if not isinstance(key, str) or not key.strip():
            raise ValueError("key must be a non-empty string")
