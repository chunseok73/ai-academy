# 31권 · 7 실습 18 청킹: 크기와 겹침(수업 t05_chunking)
from pathlib import Path

from pypdf import PdfReader

DATA = Path(__file__).parent.parent / "data"
text = "".join(p.extract_text() + "\n" for p in PdfReader(DATA / "sample_manual.pdf").pages)
print(f"전체 텍스트 {len(text)}자")


def chunking(text, size, overlap):
    """글자 수 size로 자르고, 다음 조각은 overlap만큼 겹쳐 시작 (수업 t05)"""
    if size <= 0 or not (0 <= overlap < size):
        raise ValueError(f"잘못된 설정: size={size}, overlap={overlap}")
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start : start + size])
        start += size - overlap
    return chunks


# (1) 크기 비교: 일반적 size는 영어 500~1000자, 한국어 300~600자 (수업 주석)
for size, overlap in [(100, 20), (300, 50), (600, 100)]:
    chunks = chunking(text, size, overlap)
    second = chunks[1].replace("\n", " ")[:30]
    print(f"(1) size={size:3d} overlap={overlap:3d}: 조각 {len(chunks):2d}개 | 두 번째 조각: {second}")

# (2) 겹침 확인
SIZE, OVERLAP = 300, 50
chunks = chunking(text, SIZE, OVERLAP)
print(f"(2) [{SIZE}/{OVERLAP}] 청크1의 끝:", chunks[0][-OVERLAP:].replace("\n", " "))
print(f"(2) [{SIZE}/{OVERLAP}] 청크2의 앞:", chunks[1][:OVERLAP].replace("\n", " "))

# (3) 수업 t13의 방법: 줄 단위로 나누기
lines = [p.strip() for p in text.split("\n") if p.strip()]
print(f"(3) 줄 단위: {len(lines)}개, 가장 짧은 줄 {min(map(len, lines))}자, 가장 긴 줄 {max(map(len, lines))}자")
print("(3) 짧은 줄의 예:", [ln for ln in lines if len(ln) <= 6][:4])

# (4) 잘못된 설정
try:
    chunking(text, 100, 100)
except ValueError as e:
    print("(4)", e)
