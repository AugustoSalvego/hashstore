"""Automated benchmark suite for HashStore.

The benchmark compares the custom HashStore implementation against Python's
built-in dictionary. It also records critical operations such as comparisons,
collisions, maximum bucket size, rehash count, and environment information.
"""

from __future__ import annotations

import argparse
import csv
import json
import platform
import random
import statistics
import string
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

from hashstore import HashTable

RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True)

KeyGenerator = Callable[[int], list[str]]


def ordered_keys(total_items: int) -> list[str]:
    """Generates ordered keys."""

    return [f"key_{index:08d}" for index in range(total_items)]


def reversed_keys(total_items: int) -> list[str]:
    """Generates reversed keys."""

    return [f"key_{index:08d}" for index in range(total_items, 0, -1)]


def random_keys(total_items: int) -> list[str]:
    """Generates deterministic random keys."""

    random.seed(42)
    alphabet = string.ascii_letters + string.digits
    return [
        "".join(random.choices(alphabet, k=16)) + f"_{index}"
        for index in range(total_items)
    ]


def run_hashstore_case(
    case_name: str,
    key_generator: KeyGenerator,
    total_items: int,
) -> dict[str, int | float | str]:
    """Runs one HashStore benchmark case and returns its metrics."""

    table = HashTable(capacity=16)
    keys = key_generator(total_items)

    insertion_comparisons = 0
    search_comparisons: list[int] = []

    start_insert = time.perf_counter()
    for index, key in enumerate(keys):
        stats = table.put(key, {"id": index, "payload": f"value_{index}"})
        insertion_comparisons += stats.comparisons
    insert_time = time.perf_counter() - start_insert

    start_search = time.perf_counter()
    for key in keys:
        _, stats = table.get(key)
        search_comparisons.append(stats.comparisons)
    search_time = time.perf_counter() - start_search

    metrics = table.metrics()
    return {
        "implementation": "HashStore",
        "case": case_name,
        "n": total_items,
        "insert_time_seconds": insert_time,
        "search_time_seconds": search_time,
        "total_time_seconds": insert_time + search_time,
        "insert_comparisons": insertion_comparisons,
        "avg_search_comparisons": (
            statistics.mean(search_comparisons) if search_comparisons else 0
        ),
        "max_search_comparisons": max(search_comparisons) if search_comparisons else 0,
        "collisions": metrics["total_collisions"],
        "capacity": metrics["capacity"],
        "load_factor": metrics["load_factor"],
        "max_bucket_size": metrics["max_bucket_size"],
        "rehash_count": metrics["rehash_count"],
    }


def run_python_dict_case(
    case_name: str,
    key_generator: KeyGenerator,
    total_items: int,
) -> dict[str, int | float | str]:
    """Runs an equivalent benchmark using Python's built-in dictionary."""

    data: dict[str, Any] = {}
    keys = key_generator(total_items)

    start_insert = time.perf_counter()
    for index, key in enumerate(keys):
        data[key] = {"id": index, "payload": f"value_{index}"}
    insert_time = time.perf_counter() - start_insert

    start_search = time.perf_counter()
    for key in keys:
        _ = data.get(key)
    search_time = time.perf_counter() - start_search

    return {
        "implementation": "Python dict",
        "case": case_name,
        "n": total_items,
        "insert_time_seconds": insert_time,
        "search_time_seconds": search_time,
        "total_time_seconds": insert_time + search_time,
        "insert_comparisons": 0,
        "avg_search_comparisons": 0,
        "max_search_comparisons": 0,
        "collisions": 0,
        "capacity": len(data),
        "load_factor": 0,
        "max_bucket_size": 0,
        "rehash_count": 0,
    }


def write_environment_file() -> None:
    """Saves environment information to support benchmark interpretation."""

    environment = {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "processor": platform.processor(),
        "machine": platform.machine(),
    }

    with (RESULTS_DIR / "environment.json").open("w", encoding="utf-8") as file:
        json.dump(environment, file, ensure_ascii=False, indent=2)


def parse_sizes(raw_sizes: str) -> list[int]:
    """Parses comma-separated benchmark sizes."""

    return [int(item.strip()) for item in raw_sizes.split(",") if item.strip()]


def run_benchmark(sizes: list[int]) -> None:
    """Runs all benchmark scenarios and saves the results as CSV."""

    cases: list[tuple[str, KeyGenerator]] = [
        ("ordered", ordered_keys),
        ("reversed", reversed_keys),
        ("random", random_keys),
    ]

    rows: list[dict[str, int | float | str]] = []
    for total_items in sizes:
        for case_name, key_generator in cases:
            print(f"Running HashStore case={case_name}, n={total_items}...")
            rows.append(run_hashstore_case(case_name, key_generator, total_items))

            print(f"Running Python dict case={case_name}, n={total_items}...")
            rows.append(run_python_dict_case(case_name, key_generator, total_items))

    output_path = RESULTS_DIR / "benchmark_results.csv"
    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    write_environment_file()
    print(f"Benchmark completed. Results saved to {output_path}")
    print("Environment details saved to results/environment.json")


def main() -> None:
    """Command-line entry point."""

    parser = argparse.ArgumentParser(description="Run HashStore benchmarks.")
    parser.add_argument(
        "--sizes",
        default="100,1000,10000,50000,100000",
        help="Comma-separated input sizes. Default: 100,1000,10000,50000,100000",
    )
    args = parser.parse_args()
    run_benchmark(parse_sizes(args.sizes))


if __name__ == "__main__":
    main()
