from backend.database.connection import get_connection


def inspect_database():
    connection = get_connection()

    records = connection.execute("""
        SELECT
            trains.train_number,
            trains.train_name,
            wagons.wagon_number,
            wagons.wagon_type
        FROM trains
        JOIN wagons
        ON trains.train_id = wagons.train_id
    """).fetchall()

    for record in records:
        print(dict(record))
    columns = connection.execute(
        "PRAGMA table_info(digital_seals)"
    ).fetchall()

    print("\nDigital Seals Table:")
    for column in columns:
        print(dict(column))
    seals = connection.execute("""
        SELECT * FROM digital_seals
    """).fetchall()

    print("\nRegistered Digital Seals:")
    for seal in seals:
        print(dict(seal))
    indexes = connection.execute(
        "PRAGMA index_list(seal_assignments)"
    ).fetchall()

    print("\nSeal Assignment Indexes:")
    for index in indexes:
        print(dict(index))
    assignments = connection.execute("""
        SELECT
            digital_seals.seal_uid,
            digital_seals.status,
            wagons.wagon_number,
            trains.train_number,
            seal_assignments.assigned_at,
            seal_assignments.released_at
        FROM seal_assignments
        JOIN digital_seals
            ON seal_assignments.seal_id = digital_seals.seal_id
        JOIN wagons
            ON seal_assignments.wagon_id = wagons.wagon_id
        JOIN trains
            ON wagons.train_id = trains.train_id
    """).fetchall()

    print("\nSeal Assignment Records:")
    for assignment in assignments:
        print(dict(assignment))
    connection.close()


if __name__ == "__main__":
    inspect_database()