from backend.database.connection import get_connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS trains (
            train_id INTEGER PRIMARY KEY AUTOINCREMENT,
            train_number TEXT NOT NULL UNIQUE,
            train_name TEXT NOT NULL,
            source_station TEXT NOT NULL,
            destination_station TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS wagons (
            wagon_id INTEGER PRIMARY KEY AUTOINCREMENT,
            wagon_number TEXT NOT NULL UNIQUE,
            wagon_type TEXT NOT NULL,
            train_id INTEGER NOT NULL,
            FOREIGN KEY (train_id) REFERENCES trains(train_id)
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS digital_seals (
            seal_id INTEGER PRIMARY KEY AUTOINCREMENT,
            seal_uid TEXT NOT NULL UNIQUE,
            seal_type TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available',
            battery_level INTEGER,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS seal_assignments (
            assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            seal_id INTEGER NOT NULL,
            wagon_id INTEGER NOT NULL,
            assigned_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            released_at TEXT,
            FOREIGN KEY (seal_id) REFERENCES digital_seals(seal_id),
            FOREIGN KEY (wagon_id) REFERENCES wagons(wagon_id)
        )
    """)
    connection.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        unique_active_seal
        ON seal_assignments(seal_id)
        WHERE released_at IS NULL
    """)

    connection.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        unique_active_wagon
        ON seal_assignments(wagon_id)
        WHERE released_at IS NULL
    """)
    connection.commit()
    connection.close()

    print("RailSecure database initialized successfully.")


if __name__ == "__main__":
    initialize_database()