# 32권 · 7 실습 33 자르는 방법에 따라 검색 결과가 달라질까 (수업 10/12 t07의 split_text)
from rag_lib import DATA, MemoryStore, pdf_chunks


def split_text(text, size=300, overlap=50):
    """자를 만한 곳에서 자르기 (우선순위: 문단 > 문장 끝 > 줄바꿈 > 공백 > 그래도 없으면 size)"""
    chunks, start = [], 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            window = text[start:end]
            for sep in ("\n\n", "다.", ".\n", ". ", "\n", " "):
                p = window.rfind(sep)                  # 뒤에서부터 찾은 위치
                if p > size * 0.5:                     # 너무 앞이면 조각이 작아지므로 건너뜀
                    end = start + p + len(sep)
                    break
        chunks.append(text[start:end].strip())
        if end == len(text):                           # 끝까지 잘랐으면 멈춤 (수업 코드에 없던 줄)
            break
        start = max(end - overlap, start + 1)
    return [c for c in chunks if c]


fixed = pdf_chunks(DATA / "sample_manual.pdf", 300, 50)
smart = pdf_chunks(DATA / "sample_manual.pdf", splitter=split_text)
for name, chunks in (("글자 수로 자르기", fixed), ("자를 만한 곳에서", smart)):
    ends = [c["text"].rstrip()[-8:].replace("\n", " ") for c in chunks[:4]]
    print(f"[{name}] 조각 {len(chunks)}개, 앞 4개의 끝: {ends}")

stores = {"글자 수": MemoryStore(fixed), "자를 만한 곳": MemoryStore(smart)}
for q in ["콘택트 불량률이 올라가는 원인은?", "운전 전 점검은 몇 분 걸려요?"]:
    print(f"\n[질문] {q}")
    for name, store in stores.items():
        score, c = store.search(q, k=1)[0]
        print(f"  {name:<7} 1위 {score:.4f} p.{c['metadata']['page']} | {c['text'].replace(chr(10), ' ')[:34]}...")
