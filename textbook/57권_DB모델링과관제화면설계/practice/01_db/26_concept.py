# 11 실습 26 · 개념 모델: 55권 요구사항에서 '저장할 것(개체)'과 관계 찾기
# 수업 12/15 DB 모델링 순서: 개념 -> 논리(LERD) -> 물리(PERD) -> SQL(DDL, DML, DQL) -> DBMS에 설치
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch

for name in ("Malgun Gothic", "NanumGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break

# 55권 요구사항과 시나리오 문장(줄임)
TEXTS = [
    "관제 화면은 주문 목록을 주문 시각 순으로 보여 주어야 한다",
    "작업의 상태(대기, 진행, 완료, 실패)를 DB에 저장해야 한다",
    "로봇은 기록한 좌표(선반 A~C, 포장대, origin)로 이동해야 한다",
    "관제 화면은 로봇 위치를 지도 위에 보여 주어야 한다",
    "로봇은 지정한 색의 큐브(물건)를 집고 포장대 상자에 놓아야 한다",
    "작업을 완료로, 걸린 시간과 함께 저장한다",
    "작업 통계 그래프(시간, 성공률)",
    "지금 위치 한 줄과 1초 기록(56권 11 실습 20)",
]
# 개체 후보가 되는 명사 -> 개체 이름 (같은 뜻은 하나로)
NOUNS = {"주문": "주문", "작업": "작업", "로봇": "로봇", "좌표": "장소", "선반": "장소", "포장대": "장소",
         "위치": "위치", "물건": "물건", "큐브": "물건", "기록": "위치 기록"}
found = {}
for t in TEXTS:
    for noun, entity in NOUNS.items():
        if noun in t:
            found.setdefault(entity, set()).add(noun)
print("문장에서 찾은 개체 후보:")
for e, words in found.items():
    print(f"  {e:6} <- {', '.join(sorted(words))}")
print("'위치'는 로봇의 성질(지금 위치)과 '위치 기록'으로 나눔. 상태, 시간, 색은 개체가 아니라 속성")

# (개체 A, 관계 말, 개체 B, A 하나에 B가 몇 개: 1 또는 N, B 하나에 A가 몇 개)
RELATIONS = [
    ("물건", "놓여 있는", "장소", "1", "N"),
    ("주문", "찾는", "물건", "1", "N"),
    ("주문", "처리하는", "작업", "N", "1"),
    ("로봇", "맡은", "작업", "N", "1"),
    ("로봇", "지금 위치", "지금 위치", "1", "1"),
    ("로봇", "남긴", "위치 기록", "N", "1"),
]
print("\n관계 (A : B 개수. 예: 1:N은 A 하나에 B가 여러 개)")
for a, verb, b, ab, ba in RELATIONS:
    print(f"  {a} --{verb}--> {b}   {ba}:{ab}")
print("N:M(여러 대 여러) 관계는 없음 -> 표 사이에 따로 잇는 표가 필요 없음")

POS = {"장소": (0, 2), "물건": (2, 2), "주문": (4, 2), "작업": (4, 0), "로봇": (2, 0),
       "지금 위치": (0, 0.6), "위치 기록": (0, -0.6)}
fig, ax = plt.subplots(figsize=(8, 4.5))
for a, verb, b, ab, ba in RELATIONS:
    (x1, y1), (x2, y2) = POS[a], POS[b]
    ax.plot([x1, x2], [y1, y2], color="#555")
    ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, verb, ha="center", fontsize=8, color="#3b6fb6")
    ax.text(x1 + (x2 - x1) * 0.3, y1 + (y2 - y1) * 0.3 + 0.05, ba, fontsize=11, color="#c0504d", fontweight="bold")
    ax.text(x1 + (x2 - x1) * 0.7, y1 + (y2 - y1) * 0.7 + 0.05, ab, fontsize=11, color="#c0504d", fontweight="bold")
for e, (x, y) in POS.items():
    ax.add_patch(FancyBboxPatch((x - 0.45, y - 0.22), 0.9, 0.44, boxstyle="round,pad=0.02", fc="white", ec="black", zorder=3))
    ax.text(x, y, e, ha="center", va="center", fontsize=10, zorder=4)
ax.set_xlim(-0.8, 4.8)
ax.set_ylim(-1.1, 2.6)
ax.axis("off")
ax.set_title("개념 모델: 개체와 관계 (빨간 글자: 1 또는 N)")
plt.tight_layout()
plt.show()
