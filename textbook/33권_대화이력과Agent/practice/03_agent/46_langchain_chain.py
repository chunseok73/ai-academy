# 33권 · 7 실습 46 LangChain으로 조립하기: 프롬프트 | LLM | 출력 정리 (수업 10/06 t19_agent_langchain)
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from agent_lib import llm, search

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="아래 문서를 참고하여 질문에 한국어로 짧게 답하세요.\n문서:\n{context}\n질문:\n{question}",
)
print("(1) 빈칸을 채운 프롬프트:")
print(prompt.format(context="(검색한 문서)", question="(사용자 질문)"))

chain = prompt | llm | StrOutputParser()                 # | 로 이어 붙이면 체인
print("\n(2) 체인:", " | ".join(type(x).__name__ for x in (prompt, llm, StrOutputParser())))

question = "양자 엔진의 완성으로 인류가 성간 항해에 성공한 해는?"
answer = chain.invoke({"context": "\n\n".join(search(question)), "question": question})
print(f"\n(3) invoke 결과 (str인가: {isinstance(answer, str)}): {answer.strip()}")
