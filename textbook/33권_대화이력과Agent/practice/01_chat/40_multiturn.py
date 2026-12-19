# 33권 · 7 실습 40 대화를 기억하는 채팅 v2 (수업 10/13 t12_multiturn)
# 실행: streamlit run 40_multiturn.py
import streamlit as st

from rag_lib import DATA, TS_PDF, MemoryStore, chat, context_of, pdf_chunks

TURNS = 3                                  # 기억할 지난 대화 쌍(질문+답)의 수
SYSTEM = (
    "당신은 20년 경력의 장비기술팀 베테랑으로, 현장 동료의 질문에 한국어로 답합니다.\n"
    "규칙:\n"
    "1. 아래 [근거] 안에서만 답한다.\n"
    "2. 근거에 없는 내용을 물으면 '매뉴얼에서 확인되지 않습니다.'라고만 답한다.\n"
    "3. 지난 대화를 참고하여 '그건', '그러면' 같은 말이 무엇을 가리키는지 이해한다.\n"
    "4. 답변은 3문장 이내로 짧게 한다."
)
DRAWINGS_BY_PAGE = {                       # 근거 페이지 -> (그림, 이름)
    1: (DATA / "drawing_TS2000_001.png", "TS-2000 외형도"),
    4: (DATA / "drawing_TS2000_002.png", "테스트 신호 계통도"),
}

st.title("TS-2000 설비 매뉴얼 챗봇 v2.0")
st.caption("대화를 기억하고, 출처와 도면을 보여 줌")


@st.cache_resource(show_spinner="매뉴얼을 임베딩하는 중... (처음 한 번만)")
def get_store():
    return MemoryStore(pdf_chunks(TS_PDF))


store = get_store()
if "messages" not in st.session_state:     # (1) 대화를 저장하는 곳
    st.session_state.messages = []


def render_extras(m):                      # 도면과 출처 그리기
    for img, name in m.get("drawings", []):
        st.image(str(img), caption=f"관련 도면: {name}", width=360)
    if m.get("sources"):
        with st.expander("출처 보기"):
            for s in m["sources"]:
                st.write(s)


for m in st.session_state.messages:        # (2) 다시 실행될 때마다 지난 대화를 다시 그림
    with st.chat_message(m["role"]):
        st.write(m["content"])
        render_extras(m)

question = st.chat_input("이어서 물어보세요")
if question:
    st.chat_message("user").write(question)
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("assistant"):
        with st.spinner("매뉴얼 검색 + 답변 생성 중..."):
            results = store.search(question, k=3)
            history = [{"role": m["role"], "content": m["content"]}            # (3) 최근 TURNS쌍만
                       for m in st.session_state.messages[-(TURNS * 2 + 1):-1]]
            messages = ([{"role": "system", "content": SYSTEM}] + history
                        + [{"role": "user", "content": f"{context_of(results)}[질문]\n{question}"}])
            answer = chat(messages)
            sources = [f"근거{i} | {c['metadata']['source']} {c['metadata']['page']}페이지 | "
                       + c["text"].replace("\n", " ")[:40] + "..." for i, (_, c) in enumerate(results, start=1)]
            drawings = list(dict.fromkeys(DRAWINGS_BY_PAGE[c["metadata"]["page"]] for _, c in results
                                          if c["metadata"]["page"] in DRAWINGS_BY_PAGE))
        st.write(answer)
        m_answer = {"role": "assistant", "content": answer, "sources": sources, "drawings": drawings}
        render_extras(m_answer)
    st.session_state.messages.append(m_answer)                                # (4) 답도 저장
