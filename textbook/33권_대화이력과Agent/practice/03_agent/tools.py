# 33권 · 7-9 도구(tool): 연습용 가짜 날씨 (수업은 OpenWeather API + API 키)
# 실제 날씨가 아닙니다. 인터넷과 API 키 없이 도구 호출의 흐름만 연습하려고 정해 둔 값입니다.
FAKE_WEATHER = {
    "Seoul": (2.5, "맑음"), "Busan": (8.1, "구름 조금"), "Osaka": (9.4, "흐림"),
    "Berlin": (-1.2, "눈"), "Tokyo": (7.0, "맑음"),
}


def tool_weather(city: str):
    if city not in FAKE_WEATHER:
        return {"error": f"{city}: 연습용 표에 없는 도시"}
    temp, desc = FAKE_WEATHER[city]
    return {"city": city, "temp": temp, "description": desc, "note": "연습용 가짜 날씨"}


# 도구 설명서 (OpenAI Tools 형식의 JSON 스키마): LLM은 이것을 보고 도구를 부를지, 어떤 값을 넣을지 정함
tool_weather_spec = {
    "type": "function",
    "function": {
        "name": "tool_weather",
        "description": "city 이름을 받아 해당 도시의 현재 날씨 정보를 반환합니다.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string", "description": "영문 도시명 (예: Seoul, Tokyo, New York)"}},
            "required": ["city"],
        },
    },
}
