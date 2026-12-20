# 54권 · 문제 정의 여섯 칸과 검사 규칙
import re

PARTS = {   # 칸 이름: 무엇을 적나
    "누가": "그 문제를 겪는 사람(역할). 예: 창고 작업자",
    "어디서": "언제, 어떤 곳에서. 예: 주문이 몰리는 오후의 작은 창고",
    "무엇이 문제": "지금 무엇이 불편하거나 위험한가",
    "얼마나": "그 문제의 크기를 숫자로. 예: 하루 3시간을 걷는 데 씀",
    "어떻게 해결": "로봇·AI·웹·DB가 무엇을 하나",
    "성공 기준": "다 만들었을 때 무엇을 재서 성공이라 하나(숫자)",
}
TECH = ["로봇", "ROS", "LLM", "음성", "카메라", "YOLO", "Nav2", "지도", "웹", "관제", "DB", "React", "FastAPI", "Django"]
VAGUE = ["편하게", "효율적", "스마트", "혁신", "다양한", "최적"]     # 숫자 없이 쓰면 무엇인지 알 수 없는 낱말


def check(card):
    """문제 정의(dict)를 검사해 고칠 점 목록을 돌려줌. 빈 목록이면 통과"""
    bad = []
    for part in PARTS:
        text = card.get(part, "").strip()
        if not text:
            bad.append(f"{part}: 비어 있음")
            continue
        if part in ("얼마나", "성공 기준") and not re.search(r"\d", text):
            bad.append(f"{part}: 숫자가 없음")
        if part == "어떻게 해결" and not any(t.lower() in text.lower() for t in TECH):
            bad.append(f"{part}: 쓸 기술이 보이지 않음")
        words = [v for v in VAGUE if v in text]
        if words and not re.search(r"\d", text):
            bad.append(f"{part}: 뜻이 넓은 말({', '.join(words)})만 있고 숫자가 없음")
    return bad


def to_markdown(title, card):
    lines = [f"# {title}", "", "| 칸 | 내용 |", "|---|---|"]
    lines += [f"| {p} | {card.get(p, '')} |" for p in PARTS]
    return "\n".join(lines) + "\n"
