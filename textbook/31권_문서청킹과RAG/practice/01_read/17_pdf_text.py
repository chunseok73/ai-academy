# 31권 · 7 실습 17 PDF에서 글자 꺼내기(수업 t04_pdf_parse, t13 pdf_service.extract_text)
from pathlib import Path

from pypdf import PdfReader

DATA = Path(__file__).parent.parent / "data"
OUT = Path(__file__).parent / "extracted_text.txt"

# (1) 문서 열기
reader = PdfReader(DATA / "sample_manual.pdf")
print("총 페이지 수:", len(reader.pages))

# (2) 페이지별 글자 꺼내기, 하나로 합치기
all_text = ""
for page_num, page in enumerate(reader.pages, start=1):
    text = page.extract_text()
    preview = text.strip().replace("\n", " ")[:30]
    print(f"[{page_num}페이지]({len(text)}자) | {preview}")
    all_text += text + "\n"

# (3) 파일로 저장 (기계가 읽을 수 있는 글자로 만드는 것이 임베딩의 첫걸음)
OUT.write_text(all_text, encoding="utf-8")
print(f"{OUT.name}에 저장 완료 ({len(all_text)}자)")

# (4) 표는 어떻게 꺼내지나: 4페이지 관리 규격표의 앞 3줄
lines = reader.pages[3].extract_text().split("\n")
start = next(i for i, ln in enumerate(lines) if ln.startswith("관리 항목"))
for ln in lines[start:start + 3]:
    print("  표 줄:", ln)

# (5) 수업 10/01의 짧은 PDF
short = PdfReader(DATA / "donut_report.pdf")
print("donut_report.pdf:", len(short.pages), "페이지,", len(short.pages[0].extract_text()), "자")
