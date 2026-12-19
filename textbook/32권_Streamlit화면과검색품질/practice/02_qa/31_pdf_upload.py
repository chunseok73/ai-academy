# 32권 · 7 실습 31 PDF를 올려서 묻는 화면 (수업 10/01 main.py의 file_uploader)
# 실행: streamlit run 31_pdf_upload.py
import io

import streamlit as st

from rag_lib import MemoryStore, chat, pdf_chunks

st.title("PDF 올리고 묻기")
uploaded = st.file_uploader("PDF 파일을 올리세요", type=["pdf"])
if uploaded is None:
    st.info("먼저 PDF를 올리세요.")
    st.stop()


@st.cache_resource(show_spinner="PDF를 조각내고 임베딩하는 중...")
def make_store(data, name):                  # 같은 파일이면 다시 임베딩하지 않음
    return MemoryStore(pdf_chunks(io.BytesIO(data), 300, 50, name=name))


store = make_store(uploaded.getvalue(), uploaded.name)
st.success(f"{uploaded.name}: 조각 {len(store.chunks)}개 준비 완료")

question = st.text_input("질문", placeholder="예: 소켓 접촉 저항 기준은?")
if st.button("질문하기", disabled=not question.strip()):
    results = store.search(question, k=3, threshold=0.5)
    if not results:
        st.warning("문서에서 관련 내용을 찾지 못했습니다. (점수 0.5 미만)")
        st.stop()
    context = "\n\n".join(f"[p.{c['metadata']['page']}] {c['text']}" for _, c in results)
    messages = [
        {"role": "system", "content": "[문서]만 근거로 한국어로 짧게 답하세요. "
                                      "문서에 없으면 '문서에서 찾을 수 없습니다.'라고만 답하세요."},
        {"role": "user", "content": f"[문서]\n{context}\n\n[질문]\n{question}"},
    ]
    with st.spinner("답변 생성 중..."):
        answer = chat(messages)
    st.subheader("답변")
    st.write(answer)
    st.caption("근거: " + ", ".join(f"p.{c['metadata']['page']} (점수 {s:.3f})" for s, c in results))
