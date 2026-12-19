# 7 실습 51 도구 호출 결과를 처리하는 함수
이 폴더에 my_tools.py를 만들고 run_tool_calls(tool_calls, functions) 함수를 작성합니다.
- tool_calls는 [{"id": "call_1", "function": {"name": "tool_weather", "arguments": "{\"city\": \"Busan\"}"}}, ...] 목록입니다.
  (openai의 tool_call 객체는 model_dump()로 이런 사전이 됩니다.)
- functions는 {"도구 이름": 파이썬 함수} 사전입니다.
- 각 tool_call마다 arguments(JSON 글)를 json.loads로 풀어 함수에 이름 붙은 인자로 넣고 실행합니다.
- 돌려주는 값은 [{"role": "tool", "tool_call_id": id, "content": 결과의 JSON 글}, ...] 목록이며 순서는 tool_calls와 같습니다.
- content는 json.dumps(결과, ensure_ascii=False)로 한글이 그대로 보이게 합니다.
- functions에 없는 이름이면 실행하지 않고 content를 {"error": "unknown tool: 이름"}의 JSON 글로 만듭니다.
다 만들면 py 51_make_it_check.py 로 확인합니다.
