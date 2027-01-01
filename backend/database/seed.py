from backend.database.connection import get_connection


def seed_database():
    connection = get_connection()

    connection.execute("""
        INSERT OR IGNORE INTO trains
        (train_number, train_name, source_station, destination_station)
        VALUES (?, ?, ?, ?)
    """, ("12002", "Bhopal Shatabdi Express", "New Delhi", "Rani Kamlapati"))

    train = connection.execute(
        "SELECT train_id FROM trains WHERE train_number = ?",
        ("12002",)
    ).fetchone()

    if train is not None:
        connection.execute("""
            INSERT OR IGNORE INTO wagons
            (wagon_number, wagon_type, train_id)
            VALUES (?, ?, ?)
        """, ("WGN001", "BOXN", train["train_id"]))

    connection.commit()
    connection.close()

    print("Sample data inserted successfully.")


if __name__ == "__main__":
    seed_database()