from app.db import transaction


def create_user(conn, email, name):
    with transaction(conn):
        cur = conn.execute("INSERT INTO users (email, name) VALUES (?, ?)", (email.lower(), name))
    return cur.lastrowid


def get_user(conn, user_id):
    row = conn.execute("SELECT id, email, name FROM users WHERE id = ?", (user_id,)).fetchone()
    return dict(row) if row else None


def find_by_email(conn, email):
    row = conn.execute("SELECT id, email, name FROM users WHERE email = ?", (email.lower(),)).fetchone()
    return dict(row) if row else None


def delete_user(conn, user_id):
    with transaction(conn):
        has_orders = conn.execute("SELECT 1 FROM orders WHERE user_id = ? LIMIT 1", (user_id,)).fetchone()
        if has_orders:
            raise ValueError("user has orders and can't be deleted")
        cur = conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
    return cur.rowcount == 1
