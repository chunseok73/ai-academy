# 11 실습 50 · 결과 발표에서 거꾸로 세운 일정: 무엇을, 언제까지 만들어야 하나
# 날짜는 수업 12/15에 안내된 팀 프로젝트 일정이고, 산출물별 마감은 교재가 정한 예시입니다.
from datetime import date, timedelta

TODAY = date(2026, 12, 20)            # 교재를 쓴 날. 여러분은 date.today()로 바꿔 씀
EVENTS = {"구현 끝": date(2027, 1, 22), "리허설": date(2027, 1, 22), "결과 발표": date(2027, 1, 25),
          "영상 편집, 업로드, 이력서": date(2027, 1, 26), "수료": date(2027, 1, 27)}

# 산출물: (이름, 기준 행사, 그 며칠 전까지, 준비물)
DELIVERABLES = [
    ("아키텍처, 구현 기술 그림", "결과 발표", 10, "56권 구성요소, 11 실습 51"),
    ("ERD와 SQL 파일", "결과 발표", 10, "57권 28_physical.sql, ERD 그림"),
    ("Git 저장소 정리(README, requirements)", "결과 발표", 7, "59권 RUN.md, requirements.txt"),
    ("시연 영상 원본 촬영", "리허설", 3, "11 실습 53 시연 순서"),
    ("시연 움짤(GIF)", "결과 발표", 5, "11 실습 52"),
    ("발표 자료(PPT)", "리허설", 1, "11 실습 54 이야기 구조"),
    ("면접 예상 질문과 답", "영상 편집, 업로드, 이력서", 0, "11 실습 55"),
    ("유튜브 시연 영상과 챕터", "영상 편집, 업로드, 이력서", 0, "11 실습 53, 56"),
]

print(f"오늘 {TODAY} (구현 기간 {(EVENTS['구현 끝'] - date(2026, 12, 16)).days + 1}일 가운데 "
      f"{(TODAY - date(2026, 12, 16)).days + 1}일째)\n")
rows = []
for name, event, before, src in DELIVERABLES:
    due = EVENTS[event] - timedelta(days=before)
    rows.append((due, name, src))
for due, name, src in sorted(rows):
    left = (due - TODAY).days
    week = "이번 주" if left < 7 else f"{left // 7}주 뒤"
    print(f"  {due:%m/%d}({'월화수목금토일'[due.weekday()]}) {left:3}일 남음 {week:5} {name:28} <- {src}")

weekend = [d for d, n, s in rows if d.weekday() >= 5]
print(f"\n주말이 마감인 산출물: {len(weekend)}개" + (" -> 앞 금요일로 당기기" if weekend else ""))
last = [n for d, n, s in rows if 0 <= (EVENTS["결과 발표"] - d).days <= 7]
print(f"결과 발표 전 7일 안에 마감인 산출물: {len(last)}개")
