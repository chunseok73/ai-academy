# 33권 · 7 실습 42 매뉴얼 두 개를 한 창고에 (수업 10/13 t13_multisource)
from rag_lib import DATA, MemoryStore, pdf_chunks
from drawings import detect_drawings

chunks = []
print("[적재]")
for pdf in sorted(DATA.glob("*.pdf")):                     # 폴더의 PDF 전부
    part = pdf_chunks(pdf)
    chunks += part
    print(f"  {pdf.name:<20} 조각 {len(part)}개")
store = MemoryStore(chunks)
print(f"  합계 {len(chunks)}개\n")

QUESTIONS = ["니들 침압 관리 기준은 얼마인가요?",           # WP-3000에만 있는 말
             "소켓 접촉 저항 규격은?",                      # TS-2000에만 있는 말
             "LOTO는 언제 부착하나요?",                     # 두 매뉴얼 모두
             "프로버 구조를 보여줘"]                        # 도면
for q in QUESTIONS:
    results = store.search(q, k=3)
    metas = [c["metadata"] for _, c in results]
    print(f"[질문] {q}")
    for i, (score, c) in enumerate(results, start=1):
        print(f"  근거{i} {score:.3f} | {c['metadata']['source']} {c['metadata']['page']}페이지 | "
              f"{c['text'].replace(chr(10), ' ')[:24]}...")
    for img, name in detect_drawings(q, metas):
        print(f"  -> 도면: {name} ({img.name})")
