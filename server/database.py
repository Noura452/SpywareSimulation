import sqlite3
import json
import os
from datetime import datetime


# Base project paths
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)

DATABASE_PATH = os.path.join(
    DATA_DIR,
    "telemetry.db"
)


def get_connection():
    """Create and return a connection to the local SQLite database."""
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    """Create the database and telemetry table if they do not exist."""

    os.makedirs(
        DATA_DIR,
        exist_ok=True
    )

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS telemetry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            received_at TEXT NOT NULL,
            agent_id TEXT,
            hostname TEXT,
            username TEXT,
            local_ip TEXT,
            cpu_usage REAL,
            ram_usage REAL,
            payload_json TEXT NOT NULL
        )
        """
    )

    connection.commit()
    connection.close()


def save_telemetry(data):
    """Save telemetry received from the local simulation agent."""

    connection = get_connection()
    cursor = connection.cursor()

    received_at = datetime.now().isoformat(
        timespec="seconds"
    )

    agent = data.get(
        "agent",
        {}
    )

    ram = data.get(
        "ram",
        {}
    )

    cursor.execute(
        """
        INSERT INTO telemetry (
            received_at,
            agent_id,
            hostname,
            username,
            local_ip,
            cpu_usage,
            ram_usage,
            payload_json
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            received_at,
            agent.get("agent_id"),
            data.get("hostname"),
            data.get("username"),
            data.get("local_ip"),
            data.get("cpu_usage_percent"),
            ram.get("usage_percent"),
            json.dumps(data)
        )
    )

    connection.commit()

    record_id = cursor.lastrowid

    connection.close()

    return record_id


def get_all_telemetry():
    """Return all telemetry records."""

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM telemetry
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    connection.close()

    return [
        dict(row)
        for row in rows
    ]


def get_telemetry_by_id(record_id):
    """Return one telemetry record by ID."""

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM telemetry
        WHERE id = ?
        """,
        (record_id,)
    )

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)


def get_dashboard_records():
    """Return telemetry records prepared for dashboard display."""

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            received_at,
            agent_id,
            hostname,
            username,
            local_ip,
            cpu_usage,
            ram_usage,
            payload_json
        FROM telemetry
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    connection.close()

    records = []

    for row in rows:

        item = dict(row)

        try:
            payload = json.loads(
                item.get(
                    "payload_json",
                    "{}"
                )
            )

        except (
            json.JSONDecodeError,
            TypeError
        ):
            payload = {}

        os_info = payload.get(
            "operating_system",
            {}
        )

        item["os_system"] = os_info.get(
            "system",
            "Unknown"
        )

        item["os_release"] = os_info.get(
            "release",
            "Unknown"
        )

        item["architecture"] = os_info.get(
            "architecture",
            "Unknown"
        )

        records.append(item)

    return records


def get_agent_count():
    """Return the number of unique agents."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT COUNT(DISTINCT agent_id)
        FROM telemetry
        WHERE agent_id IS NOT NULL
        """
    )

    row = cursor.fetchone()

    connection.close()

    if row:
        return row[0]

    return 0


def get_last_connection():
    """Return the timestamp of the latest telemetry record."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT received_at
        FROM telemetry
        ORDER BY id DESC
        LIMIT 1
        """
    )

    row = cursor.fetchone()

    connection.close()

    if row:
        return row[0]

    return "No data yet"


if __name__ == "__main__":

    initialize_database()

    print(
        "[+] Local telemetry database "
        "initialized successfully"
    )

    print(
        f"[+] Database path: "
        f"{DATABASE_PATH}"
    )