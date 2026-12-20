# 11 실습 3 · 문제 정의 여섯 칸 쓰고 검사하기: 막연한 문장과 구체적인 문장 비교
from pathlib import Path

from problem_lib import PARTS, check, to_markdown

VAGUE_CARD = {
    "누가": "사람들",
    "어디서": "물류 현장",
    "무엇이 문제": "일이 힘들다",
    "얼마나": "많이",
    "어떻게 해결": "스마트하게 효율적으로 처리",
    "성공 기준": "편하게 만든다",
}
GOOD_CARD = {
    "누가": "작은 온라인 쇼핑몰 창고의 작업자 2명",
    "어디서": "주문이 몰리는 오후, 선반 6칸짜리 창고",
    "무엇이 문제": "주문서를 보고 물건을 찾아 포장대까지 걸어 다니느라 포장이 밀림",
    "얼마나": "주문 1건에 평균 3분, 오후 40건이면 2시간을 걷는 데 씀",
    "어떻게 해결": "작업자가 말로 시키면 LLM이 할 일로 바꾸고, 로봇이 Nav2로 선반에 가서 카메라로 물건을 집어 포장대에 놓음. 관제 웹에서 진행 상황을 봄",
    "성공 기준": "시연 경기장에서 물건 3가지를 각각 2분 안에, 10번 중 8번 이상 포장대로 옮김",
}

print("여섯 칸:", " / ".join(PARTS))
for name, card in (("막연한 정의", VAGUE_CARD), ("구체적인 정의", GOOD_CARD)):
    bad = check(card)
    print(f"\n[{name}] 고칠 점 {len(bad)}개")
    for b in bad:
        print("  -", b)

out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
(out / "problem_card.md").write_text(to_markdown("문제 정의: 창고 물건 가져오기", GOOD_CARD), encoding="utf-8")
print("\n_out/problem_card.md")
print((out / "problem_card.md").read_text(encoding="utf-8"))
