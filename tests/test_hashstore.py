"""Correctness and robustness tests for HashStore."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from hashstore import HashTable, JsonStorage


def test_insert_search_update_delete() -> None:
    table = HashTable(capacity=4)
    table.put("student:1", {"name": "Ana"})
    value, _ = table.get("student:1")
    assert value == {"name": "Ana"}

    table.put("student:1", {"name": "Ana Maria"})
    value, _ = table.get("student:1")
    assert value == {"name": "Ana Maria"}

    removed, _ = table.delete("student:1")
    assert removed is True
    value, _ = table.get("student:1")
    assert value is None


def test_stress_insert_search() -> None:
    table = HashTable(capacity=8)
    total_records = 5_000

    for index in range(total_records):
        table.put(f"key_{index}", index)

    for index in range(total_records):
        value, _ = table.get(f"key_{index}")
        assert value == index

    assert table.size == total_records


def test_metrics_are_updated() -> None:
    table = HashTable(capacity=4)
    table.put("a", 1)
    table.put("b", 2)
    metrics = table.metrics()

    assert metrics["size"] == 2
    assert metrics["capacity"] >= 4
    assert "bucket_distribution" in metrics


def test_resize_preserves_records() -> None:
    table = HashTable(capacity=2, load_factor_limit=0.75)

    for index in range(20):
        table.put(f"item_{index}", {"index": index})

    assert table.capacity > 2
    assert table.rehash_count > 0

    for index in range(20):
        value, _ = table.get(f"item_{index}")
        assert value == {"index": index}


def test_invalid_keys_are_rejected() -> None:
    table = HashTable()

    for invalid_key in ["", "   "]:
        try:
            table.put(invalid_key, "value")
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid key was accepted")


def test_json_storage_round_trip(tmp_path: Path) -> None:
    storage = JsonStorage(tmp_path / "database.json")
    table = HashTable(capacity=4)
    table.put("course:1", {"name": "Algorithms"})
    table.put("course:2", {"name": "Data Structures"})

    storage.save(table)
    loaded_table = storage.load()

    value, _ = loaded_table.get("course:1")
    assert value == {"name": "Algorithms"}
    assert loaded_table.size == 2


if __name__ == "__main__":
    test_insert_search_update_delete()
    test_stress_insert_search()
    test_metrics_are_updated()
    test_resize_preserves_records()
    test_invalid_keys_are_rejected()
    print("All tests passed.")
