
from database.db import get_connection, create_tables


create_tables()

def create_student(username, password_hash, name):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO students (username, password_hash, name)
            VALUES (?, ?, ?)
        """, (username, password_hash, name))

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_student_by_username(username):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM students
            WHERE username = ?
        """, (username,))

        student = cursor.fetchone()
        return dict(student) if student else None

    finally:
        connection.close()


def get_student_by_id(student_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM students
            WHERE id = ?
        """, (student_id,))

        student = cursor.fetchone()
        return dict(student) if student else None

    finally:
        connection.close()


def get_all_students():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, username, name, programme, year, bio, skills
            FROM students
            ORDER BY name
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def update_profile(student_id, name, programme, year, bio, skills):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE students
            SET name = ?,
                programme = ?,
                year = ?,
                bio = ?,
                skills = ?
            WHERE id = ?
        """, (
            name, programme, year, bio, skills, student_id
        ))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def search_students(search_text):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        search_pattern = f"%{search_text}%"

        cursor.execute("""
            SELECT id, username, name, programme, year, bio, skills
            FROM students
            WHERE name LIKE ? OR username LIKE ?
            ORDER BY name
        """, (search_pattern, search_pattern))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def send_connection_request(sender_id, receiver_id):

    if sender_id == receiver_id:
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*) AS total
            FROM students
            WHERE id IN (?, ?)
        """, (sender_id, receiver_id))

        if cursor.fetchone()["total"] != 2:
            return False

        student1, student2 = sorted((sender_id, receiver_id))

        cursor.execute("""
            SELECT id FROM connections
            WHERE student1_id = ? AND student2_id = ?
        """, (student1, student2))

        if cursor.fetchone():
            return False

       
        cursor.execute("""
            SELECT id, status
            FROM connection_requests
            WHERE sender_id = ? AND receiver_id = ?
        """, (sender_id, receiver_id))

        existing = cursor.fetchone()

        if existing:
            if existing["status"] == "pending":
                return False

            cursor.execute("""
                UPDATE connection_requests
                SET status = 'pending',
                    created_at = CURRENT_TIMESTAMP
                WHERE id = ?
            """, (existing["id"],))

        else:
            cursor.execute("""
                INSERT INTO connection_requests
                (sender_id, receiver_id, status)
                VALUES (?, ?, 'pending')
            """, (sender_id, receiver_id))

        connection.commit()
        return True

    finally:
        connection.close()


def get_pending_requests(student_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                cr.id AS request_id,
                cr.sender_id,
                cr.receiver_id,
                cr.created_at,
                s.username,
                s.name,
                s.programme,
                s.year
            FROM connection_requests cr
            JOIN students s ON cr.sender_id = s.id
            WHERE cr.receiver_id = ?
              AND cr.status = 'pending'
            ORDER BY cr.created_at DESC
        """, (student_id,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def get_sent_requests(student_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                cr.id AS request_id,
                cr.sender_id,
                cr.receiver_id,
                cr.created_at,
                s.username,
                s.name
            FROM connection_requests cr
            JOIN students s ON cr.receiver_id = s.id
            WHERE cr.sender_id = ?
              AND cr.status = 'pending'
            ORDER BY cr.created_at DESC
        """, (student_id,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def accept_connection_request(request_id, receiver_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT sender_id, receiver_id
            FROM connection_requests
            WHERE id = ?
              AND receiver_id = ?
              AND status = 'pending'
        """, (request_id, receiver_id))

        request = cursor.fetchone()

        if not request:
            return False

        student1, student2 = sorted((
            request["sender_id"],
            request["receiver_id"]
        ))

        cursor.execute("""
            INSERT OR IGNORE INTO connections
            (student1_id, student2_id)
            VALUES (?, ?)
        """, (student1, student2))

        cursor.execute("""
            UPDATE connection_requests
            SET status = 'accepted'
            WHERE id = ?
        """, (request_id,))

        connection.commit()
        return True

    finally:
        connection.close()


def reject_connection_request(request_id, receiver_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE connection_requests
            SET status = 'rejected'
            WHERE id = ?
              AND receiver_id = ?
              AND status = 'pending'
        """, (request_id, receiver_id))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def cancel_connection_request(request_id, sender_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE connection_requests
            SET status = 'cancelled'
            WHERE id = ?
              AND sender_id = ?
              AND status = 'pending'
        """, (request_id, sender_id))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def get_connection_ids(student_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT student2_id AS connected_id
            FROM connections
            WHERE student1_id = ?

            UNION

            SELECT student1_id AS connected_id
            FROM connections
            WHERE student2_id = ?
        """, (student_id, student_id))

        return [row["connected_id"] for row in cursor.fetchall()]

    finally:
        connection.close()


def get_connections(student_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT s.id, s.username, s.name,
                   s.programme, s.year, s.bio, s.skills
            FROM connections c
            JOIN students s
              ON s.id = CASE
                  WHEN c.student1_id = ? THEN c.student2_id
                  ELSE c.student1_id
              END
            WHERE c.student1_id = ?
               OR c.student2_id = ?
            ORDER BY s.name
        """, (student_id, student_id, student_id))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def remove_connection(student_id, other_student_id):

    student1, student2 = sorted((
        student_id, other_student_id
    ))

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM connections
            WHERE student1_id = ?
              AND student2_id = ?
        """, (student1, student2))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def create_post(author_id, content):

    content = content.strip()

    if not content:
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO posts (author_id, content)
            VALUES (?, ?)
        """, (author_id, content))

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_all_posts(limit=100):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                p.id,
                p.author_id,
                p.content,
                p.created_at,
                s.username,
                s.name AS author_name
            FROM posts p
            JOIN students s ON p.author_id = s.id
            ORDER BY p.created_at DESC, p.id DESC
            LIMIT ?
        """, (limit,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def get_posts_by_student(student_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                p.id,
                p.author_id,
                p.content,
                p.created_at,
                s.username,
                s.name AS author_name
            FROM posts p
            JOIN students s ON p.author_id = s.id
            WHERE p.author_id = ?
            ORDER BY p.created_at DESC, p.id DESC
        """, (student_id,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def delete_post(post_id, author_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM posts
            WHERE id = ? AND author_id = ?
        """, (post_id, author_id))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()
