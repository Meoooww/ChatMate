import sqlite3
from pathlib import Path

from entity.model.progress import Progress


class SessionDAO:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True) if Path(db_path).parent != Path(".") else None

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def initialize(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS sessions (
                    session_id TEXT PRIMARY KEY,
                    user_name TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    action TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS progress (
                    session_id TEXT PRIMARY KEY,
                    repeat_count INTEGER NOT NULL DEFAULT 0,
                    shadow_count INTEGER NOT NULL DEFAULT 0,
                    fluency_sum REAL NOT NULL DEFAULT 0,
                    pronunciation_sum REAL NOT NULL DEFAULT 0,
                    comprehensibility_sum REAL NOT NULL DEFAULT 0,
                    score_count INTEGER NOT NULL DEFAULT 0
                )
                """
            )

    def create_session_if_not_exists(self, session_id: str, user_name: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO sessions(session_id, user_name) VALUES (?, ?)",
                (session_id, user_name),
            )
            conn.execute(
                "INSERT OR IGNORE INTO progress(session_id) VALUES (?)",
                (session_id,),
            )

    def append_message(self, session_id: str, role: str, content: str, action: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO messages(session_id, role, content, action) VALUES (?, ?, ?, ?)",
                (session_id, role, content, action),
            )

    def list_recent_messages(self, session_id: str, limit: int = 8) -> list[dict[str, str]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT role, content
                FROM messages
                WHERE session_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (session_id, limit),
            ).fetchall()

        rows = list(reversed(rows))
        return [{"role": row["role"], "content": row["content"]} for row in rows]

    def bump_action_counter(self, session_id: str, action: str) -> None:
        if action not in {"repeat", "shadow"}:
            return

        column = "repeat_count" if action == "repeat" else "shadow_count"
        with self._connect() as conn:
            conn.execute(
                f"UPDATE progress SET {column} = {column} + 1 WHERE session_id = ?",
                (session_id,),
            )

    def update_scores(self, session_id: str, fluency: float, pronunciation: float, comprehensibility: float) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE progress
                SET fluency_sum = fluency_sum + ?,
                    pronunciation_sum = pronunciation_sum + ?,
                    comprehensibility_sum = comprehensibility_sum + ?,
                    score_count = score_count + 1
                WHERE session_id = ?
                """,
                (fluency, pronunciation, comprehensibility, session_id),
            )

    def get_progress(self, session_id: str) -> Progress:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM progress WHERE session_id = ?",
                (session_id,),
            ).fetchone()

        if row is None:
            return Progress(session_id=session_id, repeat_count=0, shadow_count=0, fluency_avg=0.0, pronunciation_avg=0.0, comprehensibility_avg=0.0)

        count = row["score_count"] or 0
        if count == 0:
            return Progress(
                session_id=session_id,
                repeat_count=row["repeat_count"],
                shadow_count=row["shadow_count"],
                fluency_avg=0.0,
                pronunciation_avg=0.0,
                comprehensibility_avg=0.0,
            )

        return Progress(
            session_id=session_id,
            repeat_count=row["repeat_count"],
            shadow_count=row["shadow_count"],
            fluency_avg=row["fluency_sum"] / count,
            pronunciation_avg=row["pronunciation_sum"] / count,
            comprehensibility_avg=row["comprehensibility_sum"] / count,
        )
