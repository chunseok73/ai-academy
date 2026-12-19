# 33권 · 7 실습 44 바뀐 문서만 다시 임베딩하기 (수업 10/13 final/one.py의 지문(fingerprint)과 명세서(manifest))
import hashlib
import json
import shutil
from pathlib import Path

import numpy as np

from rag_lib import TS_PDF, WP_PDF, embed, pdf_chunks

STORE = Path(__file__).parent / "store"
MANIFEST = STORE / "manifest.json"


def fingerprint(path):
    """파일 내용의 지문: 한 글자라도 바뀌면 달라짐"""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]


def sync(paths):
    STORE.mkdir(exist_ok=True)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    names = [Path(p).name for p in paths]
    for p in paths:
        name, fp = Path(p).name, fingerprint(p)
        if manifest.get(name) == fp:
            print(f"  {name}: 그대로 (임베딩 안 함)")
            continue
        chunks = pdf_chunks(p)
        np.save(STORE / f"{name}.npy", embed([c["text"] for c in chunks]))
        (STORE / f"{name}.json").write_text(json.dumps(chunks, ensure_ascii=False), encoding="utf-8")
        manifest[name] = fp
        print(f"  {name}: 새로 임베딩 {len(chunks)}조각")
    for name in [n for n in manifest if n not in names]:             # 목록에서 빠진 문서는 지움
        (STORE / f"{name}.npy").unlink()
        (STORE / f"{name}.json").unlink()
        del manifest[name]
        print(f"  {name}: 창고에서 지움")
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(len(json.loads((STORE / f"{n}.json").read_text(encoding="utf-8"))) for n in manifest)
    print(f"  -> 창고: 문서 {len(manifest)}개, 조각 {total}개")


shutil.rmtree(STORE, ignore_errors=True)              # 실습을 위해 빈 창고에서 시작
print("(1) TS-2000 매뉴얼만"); sync([TS_PDF])
print("(2) 같은 목록으로 다시"); sync([TS_PDF])
print("(3) WP-3000 매뉴얼 추가"); sync([TS_PDF, WP_PDF])
print("(4) TS-2000 매뉴얼 빼기"); sync([WP_PDF])
print("manifest.json:", MANIFEST.read_text(encoding="utf-8").replace("\n", ""))
