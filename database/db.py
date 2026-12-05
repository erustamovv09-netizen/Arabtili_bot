import aiosqlite
import json
import os

DB_PATH = os.getenv(
    "DB_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "arabcha_ustoz.db"),
)

async def get_db():
    return await aiosqlite.connect(DB_PATH)

async def init_db():
    db_dir = os.path.dirname(os.path.abspath(DB_PATH))
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER UNIQUE NOT NULL,
                first_name TEXT,
                last_name TEXT,
                username TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        async with db.execute("PRAGMA table_info(users)") as cursor:
            cols = {row[1] for row in await cursor.fetchall()}
        if "last_active" not in cols:
            await db.execute("ALTER TABLE users ADD COLUMN last_active TIMESTAMP")
            await db.execute("UPDATE users SET last_active = created_at WHERE last_active IS NULL")
        await db.execute("""
            CREATE TABLE IF NOT EXISTS lesson_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL,
                lesson_id TEXT NOT NULL,
                completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(telegram_id, lesson_id)
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS test_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL,
                test_topic TEXT NOT NULL,
                score INTEGER DEFAULT 0,
                total INTEGER DEFAULT 0,
                passed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS task_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL,
                task_type TEXT NOT NULL,
                score INTEGER DEFAULT 0,
                total INTEGER DEFAULT 0,
                completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS user_sessions (
                telegram_id INTEGER NOT NULL,
                kind TEXT NOT NULL,
                data TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (telegram_id, kind)
            )
        """)
        await db.commit()

async def register_user(telegram_id: int, first_name: str, last_name: str = None, username: str = None):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO users (telegram_id, first_name, last_name, username, last_active)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(telegram_id) DO UPDATE SET
                first_name = excluded.first_name,
                last_name = excluded.last_name,
                username = excluded.username,
                last_active = CURRENT_TIMESTAMP
        """, (telegram_id, first_name, last_name, username))
        await db.commit()

async def get_user_stats(telegram_id: int) -> dict:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute(
            "SELECT COUNT(*) FROM lesson_progress WHERE telegram_id = ?", (telegram_id,)
        ) as cursor:
            lessons_count = (await cursor.fetchone())[0]
        async with db.execute(
            "SELECT SUM(score), SUM(total) FROM test_results WHERE telegram_id = ?", (telegram_id,)
        ) as cursor:
            row = await cursor.fetchone()
            total_score = row[0] or 0
            total_questions = row[1] or 0
        async with db.execute(
            "SELECT COUNT(*) FROM test_results WHERE telegram_id = ?", (telegram_id,)
        ) as cursor:
            tests_count = (await cursor.fetchone())[0]
        async with db.execute(
            "SELECT COUNT(*), COALESCE(SUM(score), 0), COALESCE(SUM(total), 0) FROM task_results WHERE telegram_id = ?",
            (telegram_id,),
        ) as cursor:
            t_row = await cursor.fetchone()
            tasks_count = t_row[0] or 0
            tasks_score = t_row[1] or 0
            tasks_total = t_row[2] or 0
    return {
        "lessons_completed": lessons_count,
        "total_score": total_score,
        "total_questions": total_questions,
        "tests_count": tests_count,
        "tasks_count": tasks_count,
        "tasks_score": tasks_score,
        "tasks_total": tasks_total,
    }

async def mark_lesson_done(telegram_id: int, lesson_id: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT OR IGNORE INTO lesson_progress (telegram_id, lesson_id)
            VALUES (?, ?)
        """, (telegram_id, lesson_id))
        await db.commit()

async def save_test_result(telegram_id: int, test_topic: str, score: int, total: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO test_results (telegram_id, test_topic, score, total)
            VALUES (?, ?, ?, ?)
        """, (telegram_id, test_topic, score, total))
        await db.commit()

async def save_task_result(telegram_id: int, task_type: str, score: int, total: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO task_results (telegram_id, task_type, score, total)
            VALUES (?, ?, ?, ?)
        """, (telegram_id, task_type, score, total))
        await db.commit()

async def get_all_users_count() -> int:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT COUNT(*) FROM users") as cursor:
            return (await cursor.fetchone())[0]

async def get_all_user_ids() -> list:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT telegram_id FROM users") as cursor:
            rows = await cursor.fetchall()
            return [row[0] for row in rows]

async def get_completed_lessons(telegram_id: int) -> set[str]:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute(
            "SELECT lesson_id FROM lesson_progress WHERE telegram_id = ?", (telegram_id,)
        ) as cursor:
            rows = await cursor.fetchall()
            return {row[0] for row in rows}

async def get_leaderboard(limit: int = 10) -> list[tuple]:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("""
            SELECT u.first_name, COALESCE(SUM(t.score), 0) AS total_score,
                   (SELECT COUNT(*) FROM lesson_progress lp WHERE lp.telegram_id = u.telegram_id) AS lessons_cnt
            FROM users u
            LEFT JOIN test_results t ON u.telegram_id = t.telegram_id
            GROUP BY u.telegram_id
            HAVING total_score > 0 OR lessons_cnt > 0
            ORDER BY total_score DESC, lessons_cnt DESC
            LIMIT ?
        """, (limit,)) as cursor:
            return await cursor.fetchall()

async def get_admin_stats() -> dict:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT COUNT(*) FROM users") as c:
            users_cnt = (await c.fetchone())[0]
        async with db.execute("SELECT COUNT(*) FROM lesson_progress") as c:
            lessons_cnt = (await c.fetchone())[0]
        async with db.execute("SELECT COUNT(*) FROM test_results") as c:
            tests_cnt = (await c.fetchone())[0]
    return {
        "users": users_cnt,
        "lessons": lessons_cnt,
        "tests": tests_cnt,
    }

async def get_users_page(limit: int = 10, offset: int = 0) -> list[tuple]:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("""
            SELECT u.telegram_id,
                   u.first_name,
                   u.last_name,
                   u.username,
                   COALESCE(u.last_active, u.created_at) AS active_at,
                   (SELECT COUNT(*) FROM lesson_progress lp WHERE lp.telegram_id = u.telegram_id) AS lessons_cnt,
                   (SELECT COUNT(*) FROM test_results tr WHERE tr.telegram_id = u.telegram_id) AS tests_cnt
            FROM users u
            ORDER BY COALESCE(u.last_active, u.created_at) DESC, u.id DESC
            LIMIT ? OFFSET ?
        """, (limit, offset)) as cursor:
            return await cursor.fetchall()


async def save_session(telegram_id: int, kind: str, data: dict):
    """Test yoki topshiriq sessiyasini bazada saqlaydi (bot restart bo'lganda ham o'chmaydi)."""
    payload = json.dumps(data, ensure_ascii=False)
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO user_sessions (telegram_id, kind, data, updated_at)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(telegram_id, kind) DO UPDATE SET
                data = excluded.data,
                updated_at = CURRENT_TIMESTAMP
        """, (telegram_id, kind, payload))
        await db.commit()


async def load_session(telegram_id: int, kind: str) -> dict | None:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute(
            "SELECT data FROM user_sessions WHERE telegram_id = ? AND kind = ?",
            (telegram_id, kind),
        ) as cursor:
            row = await cursor.fetchone()
            if not row:
                return None
            return json.loads(row[0])


async def delete_session(telegram_id: int, kind: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "DELETE FROM user_sessions WHERE telegram_id = ? AND kind = ?",
            (telegram_id, kind),
        )
        await db.commit()
