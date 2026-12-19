# 33권 · 7 실습 51 해답: 도구 호출 결과를 처리하는 함수
import json


def run_tool_calls(tool_calls, functions):
    out = []
    for tc in tool_calls:
        name = tc["function"]["name"]
        if name in functions:
            args = json.loads(tc["function"]["arguments"])
            result = functions[name](**args)
        else:
            result = {"error": f"unknown tool: {name}"}      # 모르는 도구는 실행하지 않음
        out.append({"role": "tool", "tool_call_id": tc["id"], "content": json.dumps(result, ensure_ascii=False)})
    return out
