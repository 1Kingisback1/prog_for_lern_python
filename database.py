import sqlite3
from datetime import datetime
from pathlib import Path

class Database:
    def __init__(self, db_path="learning_progress.db"):
        self.db_path = Path(db_path)
        self.conn = None
        self.init_db()

    def init_db(self):
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.execute("PRAGMA foreign_keys = ON")
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS progress (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                module_id TEXT NOT NULL,
                lesson_id TEXT NOT NULL,
                status TEXT DEFAULT 'in_progress',
                completed_at TIMESTAMP,
                score INTEGER,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, module_id, lesson_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS exercises (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                exercise_id TEXT NOT NULL,
                attempts INTEGER DEFAULT 0,
                solved INTEGER DEFAULT 0,
                last_attempt TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, exercise_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS achievements (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                badge_id TEXT NOT NULL,
                earned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, badge_id)
            )
        """)

        self.conn.commit()

    def get_or_create_user(self, username):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        
        if not user:
            cursor.execute("INSERT INTO users (username) VALUES (?)", (username,))
            self.conn.commit()
            return cursor.lastrowid
        return user[0]

    def update_lesson_progress(self, user_id, module_id, lesson_id, status, score=None):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO progress 
            (user_id, module_id, lesson_id, status, score, completed_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, module_id, lesson_id, status, score, 
              datetime.now() if status == 'completed' else None))
        self.conn.commit()

    def get_user_progress(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT module_id, COUNT(*) as total, 
                   SUM(CASE WHEN status='completed' THEN 1 ELSE 0 END) as completed
            FROM progress WHERE user_id = ?
            GROUP BY module_id
        """, (user_id,))
        return cursor.fetchall()

    def record_exercise_attempt(self, user_id, exercise_id, solved):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO exercises (user_id, exercise_id, attempts, solved, last_attempt)
            VALUES (?, ?, 1, ?, ?)
            ON CONFLICT(user_id, exercise_id) DO UPDATE SET
                attempts = attempts + 1,
                solved = MAX(solved, excluded.solved),
                last_attempt = excluded.last_attempt
        """, (user_id, exercise_id, 1 if solved else 0, datetime.now()))
        self.conn.commit()

    def award_badge(self, user_id, badge_id):
        cursor = self.conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO achievements (user_id, badge_id)
                VALUES (?, ?)
            """, (user_id, badge_id))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_user_badges(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT badge_id FROM achievements WHERE user_id = ?", (user_id,))
        return [row[0] for row in cursor.fetchall()]

    def close(self):
        if self.conn:
            self.conn.close()
