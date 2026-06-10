"""Generates benchmark charts for the project report."""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

RESULTS_DIR = Path("results")
CSV_PATH = RESULTS_DIR / "benchmark_results.csv"


def read_rows() -> list[dict[str, str]]:
    """Reads benchmark rows from the CSV file."""

    with CSV_PATH.open("r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def group_rows(
    rows: list[dict[str, str]],
    metric: str,
    implementation: str | None = None,
) -> dict[str, list[tuple[int, float]]]:
    """Groups benchmark rows by case or implementation."""

    grouped: dict[str, list[tuple[int, float]]] = defaultdict(list)
    for row in rows:
        if implementation and row["implementation"] != implementation:
            continue
        label = row["case"] if implementation else f"{row['implementation']} - {row['case']}"
        grouped[label].append((int(row["n"]), float(row[metric])))
    return grouped


def plot_grouped_metric(
    grouped: dict[str, list[tuple[int, float]]],
    ylabel: str,
    filename: str,
    use_log_y: bool = False,
) -> None:
    """Plots one grouped benchmark metric."""

    plt.figure(figsize=(9, 5.5))
    for label, values in grouped.items():
        values.sort()
        x_values = [item[0] for item in values]
        y_values = [item[1] for item in values]
        plt.plot(x_values, y_values, marker="o", label=label)

    plt.xlabel("Number of records (n)")
    plt.ylabel(ylabel)
    plt.title(f"{ylabel} by input size")
    plt.xscale("log")
    if use_log_y:
        plt.yscale("log")
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / filename, dpi=160)
    plt.close()


def plot_theoretical_growth(rows: list[dict[str, str]]) -> None:
    """Plots HashStore total time against normalized linear growth."""

    hashstore_random = [
        row for row in rows
        if row["implementation"] == "HashStore" and row["case"] == "random"
    ]
    hashstore_random.sort(key=lambda row: int(row["n"]))
    if not hashstore_random:
        return

    x_values = [int(row["n"]) for row in hashstore_random]
    y_values = [float(row["total_time_seconds"]) for row in hashstore_random]
    baseline = y_values[0] / x_values[0]
    theta_linear = [baseline * n for n in x_values]

    plt.figure(figsize=(9, 5.5))
    plt.plot(x_values, y_values, marker="o", label="Measured HashStore time")
    plt.plot(x_values, theta_linear, marker="o", label="Normalized Θ(n) reference")
    plt.xlabel("Number of records (n)")
    plt.ylabel("Total time (s)")
    plt.title("Measured total time vs theoretical linear growth")
    plt.xscale("log")
    plt.yscale("log")
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "theoretical_growth.png", dpi=160)
    plt.close()


def main() -> None:
    """Generates all benchmark charts."""

    rows = read_rows()
    plot_grouped_metric(
        group_rows(rows, "insert_time_seconds"),
        "Insertion time (s)",
        "insert_time_comparison.png",
        use_log_y=True,
    )
    plot_grouped_metric(
        group_rows(rows, "search_time_seconds"),
        "Search time (s)",
        "search_time_comparison.png",
        use_log_y=True,
    )
    plot_grouped_metric(
        group_rows(rows, "collisions", implementation="HashStore"),
        "Number of collisions",
        "hashstore_collisions.png",
    )
    plot_grouped_metric(
        group_rows(rows, "avg_search_comparisons", implementation="HashStore"),
        "Average search comparisons",
        "hashstore_avg_search_comparisons.png",
    )
    plot_grouped_metric(
        group_rows(rows, "max_bucket_size", implementation="HashStore"),
        "Maximum bucket size",
        "hashstore_max_bucket_size.png",
    )
    plot_theoretical_growth(rows)
    print("Charts generated in the results folder.")


if __name__ == "__main__":
    main()
