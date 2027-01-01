from backend.database.connection import get_connection


def assign_seal():
    connection = get_connection()

    seal = connection.execute(
        "SELECT seal_id FROM digital_seals WHERE seal_uid = ?",
        ("RS-SEAL-001",)
    ).fetchone()

    wagon = connection.execute(
        "SELECT wagon_id FROM wagons WHERE wagon_number = ?",
        ("WGN001",)
    ).fetchone()

    if seal is None or wagon is None:
        connection.close()
        raise ValueError("Seal or wagon not found.")

    existing = connection.execute("""
        SELECT assignment_id
        FROM seal_assignments
        WHERE seal_id = ? AND released_at IS NULL
    """, (seal["seal_id"],)).fetchone()

    if existing is not None:
        connection.close()
        print("Seal already has an active assignment.")
        return

    connection.execute("""
        INSERT INTO seal_assignments (seal_id, wagon_id)
        VALUES (?, ?)
    """, (seal["seal_id"], wagon["wagon_id"]))

    connection.execute("""
        UPDATE digital_seals
        SET status = 'Assigned'
        WHERE seal_id = ?
    """, (seal["seal_id"],))

    connection.commit()
    connection.close()

    print("Digital seal assigned successfully.")


if __name__ == "__main__":
    assign_seal()