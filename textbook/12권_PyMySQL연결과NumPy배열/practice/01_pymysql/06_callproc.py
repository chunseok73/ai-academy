# 12권 · 3 실습 6 프로시저 호출: callproc으로 저장 프로시저를 실행합니다.
from db_config import connect, TABLE

con = connect()
cur = con.cursor()

# 10권에서 배운 저장 프로시저를 이 실습용으로 하나 만듭니다. 이미 있으면 바꿉니다.
cur.execute(f"""create or replace procedure study_py_find(in p_keyword varchar(10))
begin
    select no, name from {TABLE} where name like concat('%', p_keyword, '%') order by no;
end""")
print("study_py_find 프로시저 준비 완료")


def find(keyword):
    cur.callproc("study_py_find", (keyword,))
    rows = cur.fetchall()
    while cur.nextset():      # 프로시저가 돌려준 나머지 결과를 비웁니다
        pass
    print(f"study_py_find('{keyword}'):", rows)


find("유")
find("")

cur.close()
con.close()
