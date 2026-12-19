# 32권 · 7 실습 27 첫 Streamlit 화면: 제목, 입력창, 슬라이더, 버튼
# 실행: streamlit run 27_hello.py  (python 27_hello.py가 아님)
import streamlit as st

st.title("첫 Streamlit 화면")
st.write("파이썬 파일 하나로 웹 화면을 만듭니다.")

name = st.text_input("이름을 입력하세요", placeholder="예: 홍길동")
level = st.slider("파이썬 실력(1~5)", 1, 5, 3)

if st.button("인사하기"):
    st.success(f"안녕하세요, {name}님! 실력 {level}단계로 시작합니다.")
else:
    st.info("이름을 넣고 버튼을 누르세요.")

print(f"[터미널] 파일 전체 실행: name={name!r}, level={level}")
