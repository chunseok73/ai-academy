# 20권 · 4 실습 57 차트용 JSON 두 개
from study_client import show

r = show("/studyapp/chart/chart_data/")
print("  파이썬으로:", r.json())
r = show("/studyapp/chart/chart_data2/")
print("  파이썬으로:", r.json())
