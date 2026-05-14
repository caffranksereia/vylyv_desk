from src.database.connection import get_connection


def find_user_by_email(email: str) -> dict | None:
    query = """
        SELECT id, name, email
        FROM users
        WHERE email = %s
        LIMIT 1
    """

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query, (email,))
            row = cursor.fetchone()

    if row is None:
        return None

    return {
        "id": row[0],
        "name": row[1],
        "email": row[2],
    }
