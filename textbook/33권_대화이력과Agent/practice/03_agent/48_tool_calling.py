# 33권 · 7 실습 48 도구 호출(tool calling): LLM이 도구와 인자를 고름 (수업 10/02 t17_rag_tools)
import json

from agent_lib import LLM_MODEL, client
from tools import tool_weather, tool_weather_spec

FUNCTIONS = {"tool_weather": tool_weather}               # 이름 -> 실제 파이썬 함수


def ask_with_tools(question):
    messages = [{"role": "system", "content": "날씨 질문이면 tool_weather 도구를 쓰고, 한국어로 짧게 답하세요."},
                {"role": "user", "content": question}]
    r = client.chat.completions.create(model=LLM_MODEL, messages=messages, tools=[tool_weather_spec],
                                       temperature=0, seed=42)
    msg = r.choices[0].message
    if not msg.tool_calls:                               # (1) 도구가 필요 없다고 판단
        return "도구 안 씀", msg.content.strip()
    messages.append(msg.model_dump(exclude_none=True))  # (2) LLM의 "이 도구를 이렇게 불러 줘"
    called = []
    for tc in msg.tool_calls:
        args = json.loads(tc.function.arguments)
        result = FUNCTIONS[tc.function.name](**args)    # (3) 실제 실행은 우리 코드가
        called.append(f"{tc.function.name}({args}) -> {result}")
        messages.append({"role": "tool", "tool_call_id": tc.id, "content": json.dumps(result, ensure_ascii=False)})
    r2 = client.chat.completions.create(model=LLM_MODEL, messages=messages, temperature=0, seed=42)
    return "; ".join(called), r2.choices[0].message.content.strip()   # (4) 결과를 보고 최종 답


for q in ["부산의 오늘 날씨는?", "おおさかのきょうのてんきは どうですか？", "Wie ist das Wetter heute in Berlin?",
          "파이썬의 리스트와 튜플의 차이는?"]:
    called, answer = ask_with_tools(q)
    first = answer.split("\n")[0]
    print(f"[질문] {q}\n  도구: {called}\n  답: {first}" + (" ...(이하 줄임)" if first != answer else "") + "\n")
