# 33권 · 7-9 Agent 실습 도우미: LangChain LLM, 작은 문서 창고, 연습용 날씨 도구
import numpy as np
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from openai import OpenAI

LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")         # 임베딩·도구 호출용
llm = ChatOpenAI(model=LLM_MODEL, base_url="http://localhost:11434/v1", api_key="ollama",
                 temperature=0, seed=42)                                         # LangChain용 (이 PC의 Ollama)

DOCS = [   # 수업 t11~t21의 sample_docs 3개 (지어낸 이야기)
    "2347년, 양자 엔진의 완성으로 인류는 마침내 성간 항해에 성공했다. 하지만 우리가 별들에게 신호를 보냈을 때, "
    "아무도 그들이 대답할 거라 기대하지 않았다. 인류 최초의 메시지는 속삭임과 함께 돌아왔다. '우리는 너희를 기다리고 있었다.'",
    "버려진 달 식민지 K-17에서 탐사대는 봉인된 하나의 방을 발견했다. 그 안에는 맥동하는 크리스털 코어가 있었다. "
    "아직 살아 있었고, 아직 꿈을 꾸고 있었으며, 멸종한 문명의 기억을 통째로 간직하고 있는 것처럼 보였다.",
    "시간은 강이 아니라 나선이다. 앞으로 한 걸음 내딛으면 고리가 조여지고, 뒤를 돌아보면 고리가 풀린다. "
    "크로노 워커들은 이를 뼈저리게 깨달았다. 그들의 미래 자신들이 계속 경고를 보내왔지만… 매번 다른 시간선에서였다.",
]


def embed(texts):
    vecs = np.array([d.embedding for d in client.embeddings.create(model="bge-m3", input=texts).data])
    return vecs / np.linalg.norm(vecs, axis=1, keepdims=True)


DOC_VECS = embed(DOCS)


def search(question, k=2):
    scores = DOC_VECS @ embed([question])[0]
    return [DOCS[i] for i in np.argsort(scores)[::-1][:k]]


RAG_PROMPT = PromptTemplate.from_template("아래 문서를 참고하여 질문에 한국어로 짧게 답하세요.\n문서:\n{context}\n질문:\n{question}")
GENERAL_PROMPT = PromptTemplate.from_template("다음 질문에 대해 한국어로 간단하고 명확하게 답변하세요.\n질문: {question}")


def rag_answer(question):
    chain = RAG_PROMPT | llm | StrOutputParser()
    return chain.invoke({"context": "\n\n".join(search(question)), "question": question}).strip()


def general_answer(question):
    chain = GENERAL_PROMPT | llm | StrOutputParser()
    return chain.invoke({"question": question}).strip()
