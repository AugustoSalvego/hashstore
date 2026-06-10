"""Command-line interface for HashStore.

Available commands:
  SET key value        -> inserts or updates a record
  GET key              -> finds a record
  DELETE key           -> removes a record
  LIST                 -> lists all records
  METRICS              -> shows hash table metrics
  SAVE                 -> saves data to database.json
  LOAD                 -> loads data from database.json
  HELP                 -> shows help
  EXIT                 -> exits the program
"""

from __future__ import annotations

import json
from typing import Any

from hashstore import HashTable, JsonStorage

HELP_TEXT = """
Commands:
  SET key value        Inserts or updates a record
  GET key              Finds a record by key
  DELETE key           Removes a record
  LIST                 Lists all records
  METRICS              Shows hash table metrics
  SAVE                 Saves data to database.json
  LOAD                 Loads data from database.json
  HELP                 Shows this help message
  EXIT                 Exits the program

Examples:
  SET student:1 {"name":"Ana","course":"Computer Science"}
  GET student:1
  DELETE student:1
""".strip()


def parse_value(raw_value: str) -> Any:
    """Parses JSON when possible, otherwise returns plain text."""

    raw_value = raw_value.strip()
    try:
        return json.loads(raw_value)
    except json.JSONDecodeError:
        return raw_value


def run_cli() -> None:
    """Runs the interactive command-line interface."""

    table = HashTable(capacity=16)
    storage = JsonStorage("database.json")

    print("HashStore - In-memory NoSQL database using a Hash Table")
    print("Type HELP to see the available commands.")

    while True:
        try:
            command_line = input("hashstore> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            break

        if not command_line:
            continue

        parts = command_line.split(maxsplit=2)
        command = parts[0].upper()

        try:
            if command == "SET":
                if len(parts) < 3:
                    print("Usage: SET key value")
                    continue

                key = parts[1]
                value = parse_value(parts[2])
                stats = table.put(key, value)
                print(
                    "OK | "
                    f"bucket={stats.bucket_index} | "
                    f"comparisons={stats.comparisons} | "
                    f"bucket_collisions={stats.collisions_seen}"
                )

            elif command == "GET":
                if len(parts) < 2:
                    print("Usage: GET key")
                    continue

                value, stats = table.get(parts[1])
                if value is None:
                    print(f"NOT FOUND | comparisons={stats.comparisons}")
                else:
                    serialized_value = json.dumps(value, ensure_ascii=False)
                    print(
                        f"{serialized_value} | "
                        f"comparisons={stats.comparisons} | "
                        f"bucket={stats.bucket_index}"
                    )

            elif command == "DELETE":
                if len(parts) < 2:
                    print("Usage: DELETE key")
                    continue

                removed, stats = table.delete(parts[1])
                status = "DELETED" if removed else "NOT FOUND"
                print(f"{status} | comparisons={stats.comparisons}")

            elif command == "LIST":
                for key, value in table.items():
                    serialized_value = json.dumps(value, ensure_ascii=False)
                    print(f"{key}: {serialized_value}")
                print(f"Total: {table.size} record(s)")

            elif command == "METRICS":
                print(json.dumps(table.metrics(), ensure_ascii=False, indent=2))

            elif command == "SAVE":
                storage.save(table)
                print("Data saved to database.json")

            elif command == "LOAD":
                table = storage.load()
                print("Data loaded from database.json")

            elif command == "HELP":
                print(HELP_TEXT)

            elif command == "EXIT":
                break

            else:
                print("Unknown command. Type HELP.")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run_cli()
