# 32권 · 7 실습 37 빈칸 완성: 버튼을 누른 횟수 세기
# 빈칸 두 줄을 고쳐, 버튼을 누를 때마다 숫자가 1씩 늘게 만드세요.
# 확인: py 37_fill_check.py  (화면으로 보려면 streamlit run 37_fill.py)
import streamlit as st

st.title("누른 횟수")
if "clicks" not in st.session_state:
    clicks = 0                         # 빈칸 1: session_state의 clicks에 처음 한 번만 0
if st.button("누르기"):
    clicks = 1                         # 빈칸 2: session_state의 clicks를 1 늘리기
st.write(f"누른 횟수: {st.session_state.get('clicks', 0)}")
