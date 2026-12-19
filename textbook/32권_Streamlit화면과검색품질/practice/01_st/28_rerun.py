# 32권 · 7 실습 28 다시 실행(rerun)과 st.session_state
import streamlit as st

st.title("누를 때마다 처음부터 다시 실행")

count = 0                              # (1) 보통 변수: 실행할 때마다 0부터
if "count" not in st.session_state:
    st.session_state.count = 0         # (2) session_state: 이 화면(세션)에서 처음 한 번만 0

if st.button("더하기"):
    count += 1
    st.session_state.count += 1

st.write(f"(1) 보통 변수 count: {count}")
st.write(f"(2) st.session_state.count: {st.session_state.count}")
