# 32권 · 7 실습 37 해답
import streamlit as st

st.title("누른 횟수")
if "clicks" not in st.session_state:
    st.session_state.clicks = 0        # 빈칸 1
if st.button("누르기"):
    st.session_state.clicks += 1       # 빈칸 2
st.write(f"누른 횟수: {st.session_state.get('clicks', 0)}")
