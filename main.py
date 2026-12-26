import sqlite3  # 임포트 에스큐엘라이트 쓰리 : SQLite 데이터베이스 파일 연결 도구
from fastapi import FastAPI  # 프롬 패스트에이피아이 임포트 패스트에이피아이
from fastapi.middleware.cors import CORSMiddleware  # 코르스 미들웨어 : 브라우저 요청 허용
from pydantic import BaseModel  # 프롬 파이단틱 임포트 베이스모델 : 요청 데이터 형식 검사

app = FastAPI()  # 앱 = 패스트에이피아이()

# 브라우저(Live Server 등)에서 오는 요청을 허용하는 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = "study.db"  # 디비 패스 = "study.db"


class TaskIn(BaseModel):  # 태스크 인 : 추가할 때 받을 데이터 모양
    title: str


def init_db():  # 이닛 디비 : tasks 테이블이 없으면 생성
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()


init_db()  # 서버 시작 시 테이블 준비


@app.get("/")  # 앳 앱 점 겟("/")
def home():
    return {"message": "나의 첫 백엔드 서버"}


@app.get("/tasks")  # 앳 앱 점 겟("/tasks") : 전체 할 일 목록 조회
def list_tasks():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, done FROM tasks ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row["id"],
            "title": row["title"],
            "done": "완료" if row["done"] else "미완료",
        }
        for row in rows
    ]


@app.post("/tasks")  # 앳 앱 점 포스트("/tasks") : 새 할 일 추가
def add_task(task: TaskIn):
    clean_title = task.title.strip()
    if not clean_title:
        return {"ok": False, "message": "내용이 비어 있습니다."}

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", (clean_title, 0))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return {"ok": True, "id": new_id, "title": clean_title, "done": "미완료"}


@app.delete("/tasks/last")  # 앳 앱 점 딜리트("/tasks/last") : 마지막 할 일 삭제
def delete_last_task():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # 가장 마지막에 입력된(id가 가장 큰) 1줄 찾기
    cursor.execute("SELECT id, title FROM tasks ORDER BY id DESC LIMIT 1")
    last_row = cursor.fetchone()

    if last_row is None:
        conn.close()
        return {"ok": False, "deleted": None}

    cursor.execute("DELETE FROM tasks WHERE id = ?", (last_row["id"],))
    conn.commit()
    conn.close()

    return {"ok": True, "deleted": {"id": last_row["id"], "title": last_row["title"]}}