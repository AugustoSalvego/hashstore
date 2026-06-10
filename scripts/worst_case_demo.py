"""Demonstrates the worst-case behavior of separate chaining.

This script intentionally forces all keys into the same bucket. It is useful for
explaining why Hash Table operations degrade from expected Theta(1) to O(n) when
all records collide.
"""

from __future__ import annotations

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from hashstore import HashTable


class ConstantHashTable(HashTable):
    """Hash Table variant that intentionally sends every key to bucket zero."""

    def _hash(self, key: str) -> int:
        return 0


def main() -> None:
    table = ConstantHashTable(capacity=128, load_factor_limit=10.0)
    total_records = 20

    for index in range(total_records):
        table.put(f"key_{index}", index)

    _, stats_first = table.get("key_0")
    _, stats_last = table.get(f"key_{total_records - 1}")
    _, stats_missing = table.get("missing_key")

    print("Worst-case demonstration with forced collisions")
    print(f"Records inserted: {total_records}")
    print(f"Maximum bucket size: {table.metrics()['max_bucket_size']}")
    print(f"Comparisons to find first key: {stats_first.comparisons}")
    print(f"Comparisons to find last key: {stats_last.comparisons}")
    print(f"Comparisons for missing key: {stats_missing.comparisons}")


if __name__ == "__main__":
    main()
