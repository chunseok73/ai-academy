# 11 실습 48 해답 · import 이름을 찾아 나누기 (빈칸: parse, 0, 0, stdlib_module_names, in, "설치 필요")
import ast
import sys


def imports_of(source):
    """파이썬 글 -> 최상위 import 이름 집합 (from . import 같은 상대 import는 뺌)"""
    tree = ast.parse(source)                                             # (1) 글을 문법 나무로
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}       # (2) 'os.path' -> 'os'
        elif isinstance(node, ast.ImportFrom) and node.level == 0:   # (3) 상대 import가 아닐 때만
            names.add(node.module.split(".")[0])
    return names


def classify(names, local):
    """이름마다 종류를 붙인 dict. local은 프로젝트 안 폴더/파일 이름 집합"""
    kinds = {}
    for name in names:
        if name in sys.stdlib_module_names:                                             # (4) 파이썬에 들어 있는 모듈 이름들
            kinds[name] = "파이썬 기본"
        elif name in local:                                            # (5)
            kinds[name] = "프로젝트 안"
        else:
            kinds[name] = "설치 필요"
    return kinds


def requirements(kinds, versions):
    """설치 필요한 것만 '이름==버전' 줄로, 이름순"""
    return sorted(f"{n}=={versions[n]}" for n, k in kinds.items() if k == "설치 필요")   # (6)
