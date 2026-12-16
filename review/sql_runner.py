"""SQL 코드 문제 실행기.

이 파일은 서버에서 import해 시험하고, 같은 원본을 브라우저의 Pyodide에서도
그대로 실행합니다. 그래서 Python 표준 라이브러리(sqlite3)만 사용합니다.

출력 형식 (예상 출력과 문자 그대로 비교합니다)
- 결과가 있는 문장마다 첫 줄은 열 이름, 그 아래는 한 행씩
- 값 사이는 " | ", NULL은 NULL로 표시
- 결과가 여러 개면 사이에 빈 줄 하나
"""
import sqlite3

MAX_ROWS = 200
SEPARATOR = " | "


def split_statements(sql):
    """세미콜론으로 문장을 나눕니다. 문자열 안의 세미콜론은 나누지 않습니다."""
    statements = []
    buffer = ""
    for char in sql:
        buffer += char
        if char == ";" and sqlite3.complete_statement(buffer):
            statements.append(buffer)
            buffer = ""
    if buffer.strip():
        statements.append(buffer)
    return statements


def format_value(value):
    if value is None:
        return "NULL"
    return str(value)


def format_result(cursor):
    lines = [SEPARATOR.join(column[0] for column in cursor.description)]
    rows = cursor.fetchmany(MAX_ROWS + 1)
    for row in rows[:MAX_ROWS]:
        lines.append(SEPARATOR.join(format_value(value) for value in row))
    if len(rows) > MAX_ROWS:
        lines.append(f"… ({MAX_ROWS}행까지만 표시했어요)")
    return "\n".join(lines)


def run_sql(setup_sql, student_sql):
    """(출력 문자열, 성공 여부)를 돌려줍니다."""
    connection = sqlite3.connect(":memory:")
    blocks = []
    try:
        if setup_sql and setup_sql.strip():
            try:
                connection.executescript(setup_sql)
            except sqlite3.Error as error:
                return (f"문제 준비 SQL 오류: {error}\n"
                        "문제 데이터에 문제가 있어요. 선생님께 알려주세요."), False
        statements = [s for s in split_statements(student_sql) if s.strip()]
        for number, statement in enumerate(statements, 1):
            try:
                cursor = connection.execute(statement)
            except sqlite3.Error as error:
                blocks.append(f"SQL 오류 ({number}번째 문장): {error}")
                return "\n\n".join(blocks), False
            if cursor.description:
                blocks.append(format_result(cursor))
        return "\n\n".join(blocks), True
    finally:
        connection.close()
