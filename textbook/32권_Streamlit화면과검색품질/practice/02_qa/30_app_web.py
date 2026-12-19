# 32권 · 7 실습 30 사내 규정 Q&A 화면 (수업 10/07 app_web.py, app_web_regen.py)
# 실행: streamlit run 30_app_web.py
import shutil

import streamlit as st

from rag_core import EMB_DIR, ask_llm, build_index, load_or_create_index, search_manual

st.set_page_config(page_title="사내 규정 Q&A", layout="wide")
st.title("사내 규정 Q&A (with RAG)")
st.caption("data/company_manual01.csv → (처음 한 번) embedding/em01.csv + em01.npy 캐시 → 다음부터 다시 사용")


@st.cache_resource(show_spinner=False)       # 다시 실행(rerun)할 때마다 파일을 읽지 않도록 한 번만
def get_index_cached():
    return load_or_create_index()


with st.sidebar:
    st.subheader("설정")
    top_k = st.slider("검색 Top-K", 1, 5, 3)
    show_similarity = st.toggle("유사도 표시", value=True)
    st.divider()
    st.subheader("캐시 관리")
    if st.button("캐시 삭제/재생성"):
        shutil.rmtree(EMB_DIR, ignore_errors=True)
        with st.spinner("임베딩을 다시 만드는 중..."):
            build_index()
        st.cache_resource.clear()            # 아래에서 새 캐시 파일을 다시 읽도록
        st.success("캐시를 다시 만들었습니다.")
    st.divider()
    st.subheader("추천 질문")
    st.code("국내 출장 식비 기준 알려줘\n연차는 반차로 쓸 수 있어?\n야근하면 보상은 어떻게 돼?\n"
            "회사 문서를 개인 메일로 보내도 돼?\n명예퇴직시 퇴직금 정산 방법은?", language=None)

try:
    with st.spinner("문서 인덱스를 준비 중입니다..."):
        docs_df, doc_emb, how = get_index_cached()
    st.success(f"인덱스 준비 완료! (문장 수: {len(docs_df)})")
except Exception as e:
    st.error(f"인덱스 준비 실패: {type(e).__name__}: {e}")
    st.stop()                                # 아래 화면은 그리지 않고 멈춤

question = st.text_input("질문을 입력하세요", placeholder="예: 국내 출장 식비 기준 알려줘")
if st.button("질문하기", type="primary", disabled=not question.strip()):
    with st.spinner("관련 규정 검색 중..."):
        hits = search_manual(docs_df, doc_emb, question, top_k=top_k)
    with st.spinner("답변 생성 중..."):
        answer = ask_llm(question, hits["content"].tolist())
    colA, colB = st.columns(2)
    with colA:
        st.subheader("답변")
        st.write(answer)
    with colB:
        st.subheader("참조 규정")
        cols = ["category", "content"] + (["similarity"] if show_similarity else [])
        st.dataframe(hits[cols].round(3), hide_index=True)
