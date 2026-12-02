import uuid

from backend.database import get_connection


def create_investigation(title, description=None):
    """Create a new investigation in the SENTINEL database."""

    # Validate the investigation title
    title = title.strip()

    if not title:
        raise ValueError("Investigation title cannot be empty.")

    # Generate a unique investigation reference
    reference = f"SEN-{uuid.uuid4().hex[:8].upper()}"

    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO investigations (reference, title, description)
            VALUES (?, ?, ?)
            """,
            (reference, title, description)
        )

        connection.commit()

        return reference

    finally:
        connection.close()

def get_investigations():
    """Retrieve all investigations from the database."""

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT id, reference, title, description, status, created_at
            FROM investigations
            ORDER BY created_at DESC
            """
        )

        investigations = cursor.fetchall()

        return investigations

    finally:
        connection.close()

def update_investigation_status(reference, new_status):
    """Update the status of an existing investigation."""

    allowed_statuses = ["Open", "In Progress", "Closed"]

    if new_status not in allowed_statuses:
        raise ValueError("Invalid investigation status.")

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE investigations
            SET status = ?
            WHERE reference = ?
            """,
            (new_status, reference)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()