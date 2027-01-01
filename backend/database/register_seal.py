from backend.database.connection import get_connection


def register_seal():
    connection = get_connection()

    connection.execute("""
        INSERT OR IGNORE INTO digital_seals
        (seal_uid, seal_type, battery_level)
        VALUES (?, ?, ?)
    """, ("RS-SEAL-001", "Electronic", 100))

    connection.commit()
    connection.close()

    print("Digital seal registered successfully.")


if __name__ == "__main__":
    register_seal()