# 31권 · 7 실습 24 CSV에 RAG로 묻기와 pandas로 계산하기(수업 t31_rag_csv)
from pathlib import Path

import pandas as pd
from rag_lib import MemoryStore, chat, rag_messages

CSV = Path(__file__).parent.parent / "data" / "csv"
enroll = pd.read_csv(CSV / "enrollments.csv").head(250)     # 시간을 줄이려고 앞 250행만 (CPU 임베딩)
lines = [f"[ENROLLMENTS#{i}] " + " | ".join(f"{c}={r[c]}" for c in enroll.columns if pd.notna(r[c]))
         for i, r in enroll.iterrows()]
chunks = [{"text": "\n".join(lines[i:i + 25]), "metadata": {"chunk_index": i // 25}}
          for i in range(0, len(lines), 25)]
store = MemoryStore(chunks)
print("enrollments 앞 250행 -> 조각", len(chunks), "개 (25행씩)")

question = "course_id가 C2인 강의의 평균 completion_rate는 몇 %인가요?"
results = store.search(question, k=3)
seen = sum(t["text"].count("course_id=C2 ") for _, t in results)
print("RAG가 본 조각:", [t["metadata"]["chunk_index"] for _, t in results], f"(C2 행 {seen}개)")
print("RAG 답:", chat(rag_messages(question, results)))

c2 = enroll[enroll["course_id"] == "C2"]["completion_rate"]
print(f"pandas 계산(같은 250행): C2 수강 {len(c2)}건, 평균 completion_rate {c2.mean():.1f}%")
