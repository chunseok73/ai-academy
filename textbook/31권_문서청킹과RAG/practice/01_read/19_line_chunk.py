# 31권 · 7 실습 19 줄을 모아 자르기: 문장 중간에서 자르지 않는 청킹
from pathlib import Path

from pypdf import PdfReader

DATA = Path(__file__).parent.parent / "data"
text = "".join(p.extract_text() + "\n" for p in PdfReader(DATA / "sample_manual.pdf").pages)


def chunking(text, size, overlap):
    """글자 수 size로 자르고, 다음 조각은 overlap만큼 겹쳐 시작 (수업 t05)"""
    if size <= 0 or not (0 <= overlap < size):
        raise ValueError(f"잘못된 설정: size={size}, overlap={overlap}")
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start : start + size])
        start += size - overlap
    return chunks


def line_chunking(text, size):
    """줄을 차례로 모으다가 size를 넘기 전에 끊는다. 한 줄이 size보다 길면 그 줄 하나가 조각"""
    chunks, cur = [], ""
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        if cur and len(cur) + 1 + len(line) > size:
            chunks.append(cur)
            cur = line
        else:
            cur = cur + "\n" + line if cur else line
    if cur:
        chunks.append(cur)
    return chunks


fixed = chunking(text, 300, 50)
lined = line_chunking(text, 300)
for name, chunks in [("글자 수로 자르기", fixed), ("줄을 모아 자르기", lined)]:
    lens = [len(c) for c in chunks]
    print(f"{name}: {len(chunks)}개, 길이 {min(lens)}~{max(lens)}자")
    for c in chunks[2:4]:
        print("   시작:", c[:18].replace("\n", " / "), "... 끝:", c[-18:].replace("\n", " / "))
