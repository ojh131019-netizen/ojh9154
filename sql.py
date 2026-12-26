import sqlite3  # 임포트 에스큐엘라이트 쓰리 : 파이썬에서 SQLite 쓰기 위한 도구 불러오기

# 1. study.db 파일에 연결하기 (없으면 새로 만듦)

connection = sqlite3.connect("study.db")  # 커넥션 = 에스큐엘라이트 쓰리.커넥트("study.db")

# 2. SQL 명령을 전달할 커서(심부름꾼) 만들기

cursor = connection.cursor()  # 커서 = 커넥션.커서()

# 3. tasks 표 만들기 (이미 있으면 또 만들지 않음)

cursor.execute("""

CREATE TABLE IF NOT EXISTS tasks (

    id INTEGER PRIMARY KEY,

    title TEXT,

    done INTEGER

)

""")  # 크리에이트 테이블 이프 낫 익시스츠 태스크스 : 할 일 표 생성

# 4. 할 일 2개 저장하기 (? 자리에 값을 안전하게 넣음)

cursor.execute(

    "INSERT INTO tasks (title, done) VALUES (?, ?)",

    ("파이썬 복습하기", 0)

)  # 인서트 인투 태스크스 ... 밸류스 (?, ?) : 첫 번째 할 일 추가 (0은 아직 안 함)

cursor.execute(

    "INSERT INTO tasks (title, done) VALUES (?, ?)",

    ("SQL 실습하기", 0)

)  # 두 번째 할 일 추가

# 5. 변경 내용 실제 파일에 저장하기 (이걸 해야 DB에 확정 저장됨!)

connection.commit()  # 커넥션.커밋()

# 6. 저장된 할 일 전체 조회하기

cursor.execute("SELECT * FROM tasks")  # 셀렉트 올 프롬 태스크스 : tasks 표의 모든 데이터 가져오기

rows = cursor.fetchall()  # 로우스 = 커서.페치올() : 가져온 줄 목록을 변수에 담기

print("저장된 할 일 목록:")

for row in rows:

    print(row)  # (id, title, done) 형태로 출력됨

# 7. 연결 닫기

connection.close()  # 커넥션.클로즈()