# 13권 · 3 실습 26 HTML 표 읽기: 웹 페이지의 <table>을 DataFrame 목록으로 읽습니다. (lxml 필요)
from pathlib import Path
import pandas as pd

tables = pd.read_html(Path(__file__).parent / "data" / "data.html")
print("읽은 표의 개수:", len(tables))
print()
print("첫 번째 표")
print(tables[0])
print()
print("두 번째 표 (name을 index로)")
print(tables[1].set_index("name"))
