# 11 실습 48 확인: 채운 함수에 작은 예제 글을 넣어 봅니다
#   사용: py 48_fill_check.py [파일]
import importlib.util
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("48_fill_reqs.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 (SyntaxError, {e.lineno}번째 줄 근처)")

SRC = """
import os.path, json
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mvp.app import create_app
from . import store
from .checker import check_plan
import dotenv
"""
cases = []
try:
    names = m.imports_of(SRC)
    cases.append(("이름 다섯 개를 찾음", names == {"os", "json", "fastapi", "mvp", "dotenv"}, sorted(names)))
    cases.append(("상대 import(store, checker)는 뺌", not names & {"store", "checker", None}, ""))
    kinds = m.classify(names, {"mvp", "tests"})
    cases.append(("os, json은 파이썬 기본", kinds.get("os") == kinds.get("json") == "파이썬 기본", ""))
    cases.append(("mvp는 프로젝트 안", kinds.get("mvp") == "프로젝트 안", kinds.get("mvp")))
    cases.append(("fastapi, dotenv는 설치 필요", kinds.get("fastapi") == kinds.get("dotenv") == "설치 필요", ""))
    reqs = m.requirements(kinds, {"fastapi": "0.1", "dotenv": "1.0"})
    cases.append(("requirements는 이름순 두 줄", reqs == ["dotenv==1.0", "fastapi==0.1"], reqs))
except Exception as e:                      # 빈칸 때문에 실행 중 오류가 나도 결과를 보여 줌
    cases.append((f"실행 중 오류 {type(e).__name__}", False, e))
ok = 0
for title, good, got in cases:
    ok += good
    print(("통과 " if good else "다시 ") + title + ("" if good else f"  (지금: {got})"))
print(f"{ok}/6 통과")
