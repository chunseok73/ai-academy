# 11 실습 49 해답 · 두 PC의 환경(env.json)을 비교해 다른 곳만 돌려주기
#   사용: py env_diff.py [내 env.json] [다른 env.json]
import json
import sys
from pathlib import Path

NONE = "없음"


def diff_env(a, b):
    """(종류, 이름, a 값, b 값) 목록. 같은 것은 빼고 os, python, package, port 순서"""
    out = []
    for key in ["os", "python"]:
        if a.get(key) != b.get(key):
            out.append((key, key, a.get(key, NONE), b.get(key, NONE)))
    for kind, field in [("package", "packages"), ("port", "ports")]:
        pa, pb = a.get(field, {}), b.get(field, {})
        for name in sorted(set(pa) | set(pb)):
            va, vb = pa.get(name, NONE), pb.get(name, NONE)
            if va != vb:
                out.append((kind, name, va, vb))
    return out


if __name__ == "__main__":
    here = Path.cwd()                      # 01_repro 폴더에서 실행
    mine = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "_out" / "env.json"
    other = Path(sys.argv[2]) if len(sys.argv) > 2 else here / "env_other.json"
    rows = diff_env(json.loads(mine.read_text(encoding="utf-8")), json.loads(other.read_text(encoding="utf-8")))
    print(f"{'종류':8}{'이름':16}{'이 PC':12}다른 PC")
    for kind, name, va, vb in rows:
        print(f"{kind:8}{name:16}{str(va):12}{vb}")
    print(f"다른 곳 {len(rows)}개")
