# 33권 · 7 실습 49 Agent 채팅 화면 (수업 10/06 t21_agent_routerchain_tool의 main.py)
# 실행: streamlit run 49_agent_app.py
import importlib

import streamlit as st

router = importlib.import_module("47_router")         # 이름이 숫자로 시작하는 파일은 import 문 대신 이렇게 불러옴

st.title("LangChain Agent 채팅")
st.caption("질문을 보고 RAG(문서) / GENERAL(일반) / WEATHER(연습용 날씨 도구) 중 하나를 골라 답합니다.")
if "messages" not in st.session_state:
    st.session_state.messages = []
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        if m.get("action"):
            st.caption(f"[Agent 판단] {m['action']}")
        st.write(m["content"])

question = st.chat_input("무엇이든 물어보세요")
if question:
    st.chat_message("user").write(question)
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("assistant"):
        with st.spinner("판단하고 답하는 중..."):
            action, answer = router.agent_answer(question)
        st.caption(f"[Agent 판단] {action}")
        st.write(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer, "action": action})
