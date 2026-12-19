# 31권 · 7 실습 20 CSV를 자연어 조각으로(수업 t31_rag_csv의 _row_to_nl, rows_per_chunk)
from pathlib import Path

import pandas as pd

CSV = Path(__file__).parent.parent / "data" / "csv"


def row_to_nl(name, row, idx):
    """한 행을 '이름=값 | 이름=값' 한 줄로 (수업 코드를 줄인 것)"""
    pairs = " | ".join(f"{col}={row[col]}" for col in row.index if pd.notna(row[col]))
    return f"[{name.upper()}#{idx}] {pairs}"


def csv_chunks(name, rows_per_chunk=25):
    df = pd.read_csv(CSV / f"{name}.csv")
    lines = [row_to_nl(name, row, idx) for idx, row in df.iterrows()]
    chunks = []
    for i in range(0, len(lines), rows_per_chunk):
        chunks.append({"text": "\n".join(lines[i:i + rows_per_chunk]),
                       "metadata": {"source": f"csv:{name}", "chunk_index": i // rows_per_chunk}})
    return df, chunks


total = 0
for name in ["users", "courses", "enrollments", "payments", "reviews"]:
    df, chunks = csv_chunks(name)
    total += len(chunks)
    print(f"{name:<12} {len(df):4d}행 -> 조각 {len(chunks):2d}개")
print("전체 조각:", total)

_, chunks = csv_chunks("enrollments")
print("enrollments 첫 조각의 앞 2줄:")
for ln in chunks[0]["text"].split("\n")[:2]:
    print("  " + ln)
print("metadata:", chunks[0]["metadata"])
