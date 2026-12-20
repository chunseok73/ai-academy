# 11 실습 55 · LLM 면접관: 프로젝트 사실을 주고 예상 질문을 뽑게 한 뒤, 질문이 여러 갈래를 고루 묻는지 검사
# 수업 12/15의 2차(면접) 준비: 지원 동기, 자신감, 스토리. 답은 LLM이 아니라 내가 씁니다.
import json
import re

from llm_lib import ask_llm

FACTS = """프로젝트: 말로 시키는 물류 로봇 (팀 프로젝트, 구현 12/16~1/22)
구성: 관제 화면, FastAPI 서버, MariaDB, Ollama qwen2.5(로컬 LLM), ROS 2 Nav2 로봇
내가 맡은 일: LLM 계획 검사기, 상자 좌표 변환 함수, 자동 시험 21개
숫자: 물 한 병 가져오기 80초(가짜 로봇), 집기 성공률은 리허설에서 측정
어려웠던 점: VLLM 상자 좌표가 비율/픽셀로 섞여 로봇이 멈춤 -> 시험을 먼저 쓰고 고침
한계: 물건 두 개 요청을 한 개로 처리함, 로봇 시간 부족"""
# 갈래: 이름 -> 질문에 들어 있으면 그 갈래로 보는 낱말
KINDS = {"기술 선택": ["왜", "선택", "대신", "고른"], "문제 해결": ["어려", "문제", "해결", "버그", "실패"],
         "내 역할": ["맡", "역할", "기여", "본인"], "한계와 개선": ["한계", "개선", "다음", "아쉬", "보완"],
         "숫자와 검증": ["측정", "성공률", "시험", "테스트", "검증", "몇"]}

system = ("너는 신입 개발자 면접관이다. 주어진 프로젝트 사실만 보고 면접 질문 6개를 만들어라. "
          '반드시 JSON 하나만 답하라: {"questions": ["질문1", ...]}')
text, sec = ask_llm(system, FACTS)
m = re.search(r"\{.*\}", text, re.S)
questions = json.loads(m.group())["questions"] if m else []
print(f"질문 {len(questions)}개, {sec:.0f}초 걸림")
counts = {k: 0 for k in KINDS}
for i, q in enumerate(questions, 1):
    kinds = [k for k, words in KINDS.items() if any(w in q for w in words)]
    for k in kinds:
        counts[k] += 1
    print(f"  {i}. {q}\n     -> {', '.join(kinds) or '갈래 없음'}")
print("\n갈래별 질문 수:", counts)
missing = [k for k, n in counts.items() if n == 0]
print("빠진 갈래:", missing or "없음", "-> 빠진 갈래는 직접 질문을 만들어 답을 준비" if missing else "")
