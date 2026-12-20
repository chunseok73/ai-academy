# 11 실습 48 · 빈칸 채우기: import 이름을 찾아 '파이썬 기본 / 프로젝트 안 / 설치 필요'로 나누기 (11 실습 43의 핵심)
# ____ 여섯 곳을 채운 뒤  py 48_fill_check.py  로 확인합니다.
import ast
import sys


def imports_of(source):
    """파이썬 글 -> 최상위 import 이름 집합 (from . import 같은 상대 import는 뺌)"""
    tree = ast.____(source)                                             # (1) 글을 문법 나무로
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[____] for a in node.names}       # (2) 'os.path' -> 'os'
        elif isinstance(node, ast.ImportFrom) and node.level == ____:   # (3) 상대 import가 아닐 때만
            names.add(node.module.split(".")[0])
    return names


def classify(names, local):
    """이름마다 종류를 붙인 dict. local은 프로젝트 안 폴더/파일 이름 집합"""
    kinds = {}
    for name in names:
        if name in sys.____:                                             # (4) 파이썬에 들어 있는 모듈 이름들
            kinds[name] = "파이썬 기본"
        elif name ____ local:                                            # (5)
            kinds[name] = "프로젝트 안"
        else:
            kinds[name] = "설치 필요"
    return kinds


def requirements(kinds, versions):
    """설치 필요한 것만 '이름==버전' 줄로, 이름순"""
    return sorted(f"{n}=={versions[n]}" for n, k in kinds.items() if k == ____)   # (6)
