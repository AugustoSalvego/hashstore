"""HashStore Flask web application."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, render_template, request

from hashstore.hash_table import HashTable
from hashstore.storage import JsonStorage

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "database.json"

app = Flask(__name__)

database = HashTable(capacity=16)
storage = JsonStorage(DATABASE_PATH)


def operation_payload(stats) -> dict[str, int]:
    """Converts operation statistics to a JSON-friendly dictionary."""

    return {
        "comparisons": stats.comparisons,
        "collisions_seen": stats.collisions_seen,
        "bucket_index": stats.bucket_index,
    }


def parse_record_value(raw_value: str) -> Any:
    """Parses JSON input when possible, otherwise keeps the value as text."""

    raw_value = raw_value.strip()
    try:
        return json.loads(raw_value)
    except json.JSONDecodeError:
        return raw_value


@app.route("/")
def index():
    """Renders the main interface."""

    return render_template("index.html")


@app.route("/api/insert", methods=["POST"])
def insert():
    """Inserts or updates a record."""

    data = request.json or {}
    key = str(data.get("key", "")).strip()
    raw_value = str(data.get("value", "")).strip()

    if not key or not raw_value:
        return jsonify({
            "success": False,
            "message_code": "fields_required",
            "message": "Please fill in both key and value.",
        }), 400

    try:
        value = parse_record_value(raw_value)
        stats = database.put(key, value)
    except ValueError as error:
        return jsonify({
            "success": False,
            "message_code": "invalid_input",
            "message": str(error),
        }), 400

    return jsonify({
        "success": True,
        "message_code": "record_saved",
        "message": f"Record '{key}' saved successfully.",
        "key": key,
        "operation": operation_payload(stats),
        "metrics": database.metrics(),
    })


@app.route("/api/get/<path:key>")
def get_value(key: str):
    """Returns a record by key."""

    try:
        value, stats = database.get(key)
    except ValueError as error:
        return jsonify({
            "success": False,
            "message_code": "invalid_input",
            "message": str(error),
        }), 400

    if value is None:
        return jsonify({
            "success": False,
            "message_code": "record_not_found",
            "message": "Record not found.",
            "operation": operation_payload(stats),
        }), 404

    return jsonify({
        "success": True,
        "message_code": "record_found",
        "message": f"Record '{key}' found.",
        "key": key,
        "value": value,
        "operation": operation_payload(stats),
    })


@app.route("/api/delete/<path:key>", methods=["DELETE"])
def delete(key: str):
    """Deletes a record by key."""

    try:
        removed, stats = database.delete(key)
    except ValueError as error:
        return jsonify({
            "success": False,
            "message_code": "invalid_input",
            "message": str(error),
        }), 400

    if not removed:
        return jsonify({
            "success": False,
            "message_code": "record_not_found",
            "message": "Record not found.",
            "operation": operation_payload(stats),
        }), 404

    return jsonify({
        "success": True,
        "message_code": "record_deleted",
        "message": f"Record '{key}' deleted.",
        "key": key,
        "operation": operation_payload(stats),
        "metrics": database.metrics(),
    })


@app.route("/api/list")
def list_records():
    """Lists all records and current table metrics."""

    return jsonify({
        "success": True,
        "items": database.items(),
        "metrics": database.metrics(),
    })


@app.route("/api/stats")
def stats():
    """Returns current table metrics."""

    return jsonify(database.metrics())


@app.route("/api/save", methods=["POST"])
def save():
    """Saves the current database state."""

    storage.save(database)
    return jsonify({
        "success": True,
        "message_code": "database_saved",
        "message": "Database saved to database.json.",
    })


@app.route("/api/load", methods=["POST"])
def load():
    """Loads the database state from disk."""

    global database

    database = storage.load()
    return jsonify({
        "success": True,
        "message_code": "database_loaded",
        "message": "Database loaded from database.json.",
        "metrics": database.metrics(),
    })


@app.route("/api/benchmark", methods=["POST"])
def benchmark():
    """Runs the benchmark and regenerates charts."""

    try:
        subprocess.run([sys.executable, "benchmark.py"], cwd=BASE_DIR, check=True)
        subprocess.run([sys.executable, "generate_charts.py"], cwd=BASE_DIR, check=True)
        return jsonify({
            "success": True,
            "message_code": "benchmark_completed",
            "message": "Benchmark completed. Charts were updated in the results folder.",
        })
    except Exception as error:
        return jsonify({
            "success": False,
            "message_code": "benchmark_failed",
            "message": str(error),
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
