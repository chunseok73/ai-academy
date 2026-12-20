# 55권 · 요구사항 한 문장을 검사하는 규칙
import re

VAGUE = ["빠르게", "빨리", "쉽게", "편하게", "적절히", "잘", "많이", "가능한", "최대한", "효율적", "스마트"]
ENDINGS = ("야 한다", "둔다", "않는다")      # ~해야 한다, ~어야 한다, ~와야 한다...
AND_WORDS = ["하고 ", "그리고", "또한", " 및 "]


def check_req(kind, text):
    """kind: F(기능) 또는 N(비기능). 고칠 점 목록을 돌려줌. 빈 목록이면 통과"""
    bad = []
    if not text.rstrip(".").endswith(ENDINGS):
        bad.append("'~해야 한다'로 끝나지 않음(꼭 해야 하는지 알 수 없음)")
    words = [v for v in VAGUE if re.search(rf"(^|\s){v}", text)]
    if words:
        bad.append(f"막연한 말: {', '.join(words)}")
    if kind == "N" and not re.search(r"\d", text) and ".env" not in text:
        bad.append("비기능 요구사항에 숫자가 없음(잴 수 없음)")
    joined = [w.strip() for w in AND_WORDS if w in text]
    if joined:
        bad.append(f"두 가지를 한 문장에({', '.join(joined)}) -> 둘로 나누기")
    return bad
