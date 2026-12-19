# 33권 · 7 실습 39 채팅 화면 v1 (수업 10/13 t11_chat_ui)
# 실행: streamlit run 39_chat_ui.py
import streamlit as st

from rag_lib import DATA, TS_PDF, MemoryStore, chat, pdf_chunks

st.title("TS-2000 설비 매뉴얼 챗봇 v1.0")
st.caption("우리 회사 매뉴얼로 대답하는 현장 도우미")
st.sidebar.image(str(DATA / "drawing_TS2000_001.png"), caption="TS-2000 외형도")


@st.cache_resource(show_spinner="매뉴얼을 임베딩하는 중... (처음 한 번만)")
def get_store():
    return MemoryStore(pdf_chunks(TS_PDF))


store = get_store()
question = st.chat_input("설비에 대해 물어보세요")          # 화면 맨 아래 입력창
if question:
    st.chat_message("user").write(question)                 # 사용자 말풍선
    with st.chat_message("assistant"):                       # AI 말풍선
        with st.spinner("매뉴얼 검색 + 답변 생성 중..."):
            context = "\n\n".join(c["text"] for _, c in store.search(question, k=3))
            answer = chat([
                {"role": "system", "content": "당신은 반도체 테스트 설비 매뉴얼을 근거로 답하는 현장 도우미입니다.\n"
                                              "아래 [매뉴얼 발췌] 내용만 근거로 한국어로 짧게 답하세요."},
                {"role": "user", "content": f"[매뉴얼 발췌]\n{context}\n\n[질문]\n{question}"},
            ])
        st.write(answer)
print("화면 다시 그려짐 (rerun)")
