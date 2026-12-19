# 32권 · 7 실습 29 터미널에서 묻는 사내 규정 Q&A (수업 10/07 rag/app.py)
import shutil

from rag_core import EMB_DIR, ask_llm, load_or_create_index, search_manual

shutil.rmtree(EMB_DIR, ignore_errors=True)            # 실습을 위해 캐시를 지우고 시작
for n in (1, 2):
    df, emb, how = load_or_create_index()
    done = "캐시 파일을 읽음" if how == "cache" else "임베딩을 만들어 캐시 저장"
    print(f"{n}번째 준비: {done} (문장 {len(df)}개, 벡터 {emb.shape})")

print("종료: exit / quit / 나가기")
while True:
    question = input("\n질문> ").strip()
    if question.lower() in ("exit", "quit") or question == "나가기":
        print("종료합니다.")
        break
    if not question:
        continue
    hits = search_manual(df, emb, question, top_k=3)
    print("[답변]")
    print(ask_llm(question, hits["content"].tolist()))
    print("[참조 규정 Top-3]")
    for i, row in enumerate(hits.itertuples(index=False), start=1):
        print(f"{i}. (sim={row.similarity:.3f}) {row.content}")
