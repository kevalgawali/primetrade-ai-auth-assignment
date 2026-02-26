from app.db.session import get_conn, put_conn


# ── Users ───────────────────────────────────────────────

def create_user(name: str, email: str, hashed_password: str, role: str = "user") -> dict:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s) RETURNING id, name, email, role, created_at",
                (name, email, hashed_password, role),
            )
            row = cur.fetchone()
        conn.commit()
        return _user_row(row)
    finally:
        put_conn(conn)


def get_user_by_email(email: str) -> dict | None:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, email, password, role, created_at FROM users WHERE email = %s", (email,))
            row = cur.fetchone()
        return _user_row_full(row) if row else None
    finally:
        put_conn(conn)


def get_user_by_id(user_id: int) -> dict | None:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, email, role, created_at FROM users WHERE id = %s", (user_id,))
            row = cur.fetchone()
        return _user_row(row) if row else None
    finally:
        put_conn(conn)


def get_all_users() -> list[dict]:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, email, role, created_at FROM users ORDER BY id")
            rows = cur.fetchall()
        return [_user_row(r) for r in rows]
    finally:
        put_conn(conn)


def delete_user(user_id: int) -> bool:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM users WHERE id = %s", (user_id,))
            deleted = cur.rowcount > 0
        conn.commit()
        return deleted
    finally:
        put_conn(conn)


def _user_row(row) -> dict:
    return {"id": row[0], "name": row[1], "email": row[2], "role": row[3], "created_at": str(row[4])}


def _user_row_full(row) -> dict:
    return {"id": row[0], "name": row[1], "email": row[2], "password": row[3], "role": row[4], "created_at": str(row[5])}


# ── Tasks ───────────────────────────────────────────────

def create_task(title: str, description: str, user_id: int) -> dict:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO tasks (title, description, user_id) VALUES (%s, %s, %s) RETURNING id, title, description, status, user_id, created_at, updated_at",
                (title, description, user_id),
            )
            row = cur.fetchone()
        conn.commit()
        return _task_row(row)
    finally:
        put_conn(conn)


def get_tasks_by_user(user_id: int) -> list[dict]:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, title, description, status, user_id, created_at, updated_at FROM tasks WHERE user_id = %s ORDER BY created_at DESC",
                (user_id,),
            )
            rows = cur.fetchall()
        return [_task_row(r) for r in rows]
    finally:
        put_conn(conn)


def get_task_by_id(task_id: int) -> dict | None:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, title, description, status, user_id, created_at, updated_at FROM tasks WHERE id = %s", (task_id,))
            row = cur.fetchone()
        return _task_row(row) if row else None
    finally:
        put_conn(conn)


def update_task(task_id: int, title: str, description: str, status: str) -> dict | None:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE tasks SET title = %s, description = %s, status = %s, updated_at = NOW() WHERE id = %s RETURNING id, title, description, status, user_id, created_at, updated_at",
                (title, description, status, task_id),
            )
            row = cur.fetchone()
        conn.commit()
        return _task_row(row) if row else None
    finally:
        put_conn(conn)


def delete_task(task_id: int) -> bool:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
            deleted = cur.rowcount > 0
        conn.commit()
        return deleted
    finally:
        put_conn(conn)


def _task_row(row) -> dict:
    return {
        "id": row[0],
        "title": row[1],
        "description": row[2],
        "status": row[3],
        "user_id": row[4],
        "created_at": str(row[5]),
        "updated_at": str(row[6]),
    }
