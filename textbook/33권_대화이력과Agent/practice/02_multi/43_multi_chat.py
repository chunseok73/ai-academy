# 33권 · 7 실습 43 매뉴얼 두 개를 쓰는 채팅 v3 (수업 10/13 final/one.py를 줄임)
# 실행: streamlit run 43_multi_chat.py
import streamlit as st

from rag_lib import DATA, MemoryStore, chat, context_of, pdf_chunks
from drawings import detect_drawings

TURNS = 3
SYSTEM = (
    "당신은 20년 경력의 장비기술팀 베테랑으로, 현장 동료의 질문에 한국어로 답합니다.\n"
    "규칙:\n"
    "1. 아래 [근거] 안에서만 답한다.\n"
    "2. 근거에 없는 내용을 물으면 '매뉴얼에서 확인되지 않습니다.'라고만 답한다.\n"
    "3. 지난 대화를 참고하여 '그건', '그러면' 같은 말이 무엇을 가리키는지 이해한다.\n"
    "4. 답변은 3문장 이내로 짧게 한다."
)
PDFS = sorted(DATA.glob("*.pdf"))

st.set_page_config(page_title="설비 매뉴얼 챗봇 v3", layout="wide")
st.title("설비 매뉴얼 챗봇 v3.0")
st.caption("여러 매뉴얼에서 찾아 답하고, 출처는 '파일 이름 N페이지'로")


@st.cache_resource(show_spinner="매뉴얼을 임베딩하는 중... (처음 한 번만)")
def get_store():
    return MemoryStore([c for pdf in PDFS for c in pdf_chunks(pdf)])


store = get_store()
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.subheader("적재 문서")
    for pdf in PDFS:
        st.write(f"- {pdf.name}")
    st.caption(f"조각 {len(store.chunks)}개")
    if st.button("대화 초기화"):
        st.session_state.messages = []
        st.rerun()                                   # 지금 바로 처음부터 다시 실행


def render_extras(m):
    for img, name in m.get("drawings", []):
        st.image(str(img), caption=f"관련 도면: {name}", width=420)
    if m.get("sources"):
        with st.expander("출처 보기"):
            for s in m["sources"]:
                st.write(s)


for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])
        render_extras(m)

question = st.chat_input("두 설비(TS-2000, WP-3000)에 대해 물어보세요")
if question:
    st.chat_message("user").write(question)
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("assistant"):
        with st.spinner("매뉴얼 검색 + 답변 생성 중..."):
            results = store.search(question, k=3)
            history = [{"role": m["role"], "content": m["content"]}
                       for m in st.session_state.messages[-(TURNS * 2 + 1):-1]]
            answer = chat([{"role": "system", "content": SYSTEM}] + history
                          + [{"role": "user", "content": f"{context_of(results)}[질문]\n{question}"}])
            metas = [c["metadata"] for _, c in results]
            sources = [f"근거{i} | {m['source']} {m['page']}페이지" for i, m in enumerate(metas, start=1)]
            drawings = detect_drawings(question, metas)
        st.write(answer)
        m_answer = {"role": "assistant", "content": answer, "sources": sources, "drawings": drawings}
        render_extras(m_answer)
    st.session_state.messages.append(m_answer)
