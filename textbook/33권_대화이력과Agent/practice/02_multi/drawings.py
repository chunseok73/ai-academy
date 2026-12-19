# 33권 · 문서(PDF)별 도면 고르기 (수업 10/13 t13_multisource, final/one.py의 detect_drawings)
from rag_lib import DATA

_T1, _T2 = DATA / "drawing_TS2000_001.png", DATA / "drawing_TS2000_002.png"
_W1, _W2 = DATA / "drawing_WP3000_001.png", DATA / "drawing_WP3000_002.png"
DRAWINGS_BY_SOURCE = {
    "sample_manual.pdf": {                                    # TS-2000
        "keywords": {"외형": (_T1, "TS-2000 외형도"), "구조": (_T1, "TS-2000 외형도"), "핸들러": (_T1, "TS-2000 외형도"),
                     "계통": (_T2, "테스트 신호 계통도"), "소켓": (_T2, "테스트 신호 계통도"), "TIB": (_T2, "테스트 신호 계통도")},
        "pages": {1: (_T1, "TS-2000 외형도"), 4: (_T2, "테스트 신호 계통도")},
    },
    "wp3000_manual.pdf": {                                    # WP-3000
        "keywords": {"외형": (_W1, "WP-3000 외형도"), "구조": (_W1, "WP-3000 외형도"), "프로버": (_W1, "WP-3000 외형도"),
                     "계통": (_W2, "프로브 신호 계통도"), "니들": (_W2, "프로브 신호 계통도"), "침압": (_W2, "프로브 신호 계통도")},
        "pages": {1: (_W1, "WP-3000 외형도"), 4: (_W2, "프로브 신호 계통도")},
    },
}
WANT = ["보여", "도면", "그림", "구조", "외형", "계통"]       # 도면을 원하는 말 (final/one.py의 의도 게이트)


def detect_drawings(question, metas, gate=True):
    if gate and not any(w in question for w in WANT):          # (0) 도면을 원하지 않으면 띄우지 않음
        return []
    srcs = [m["source"] for m in metas]
    if not srcs:
        return []
    src = max(set(srcs), key=srcs.count)                       # (1) 근거에 가장 많이 나온 문서
    table = DRAWINGS_BY_SOURCE.get(src)
    if table is None:
        return []
    found = [v for w, v in table["keywords"].items() if w in question]                       # (2) 질문 낱말
    if not found:
        found = [table["pages"][m["page"]] for m in metas if m["source"] == src and m["page"] in table["pages"]]  # (3) 페이지
    return list(dict.fromkeys(found))                          # 같은 그림은 한 번만
