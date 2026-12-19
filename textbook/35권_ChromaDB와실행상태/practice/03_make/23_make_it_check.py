# 35권 · 8 실습 23 확인 스크립트: my_store.py의 add_chunks()와 search()를 검사합니다
# 사용법: py 23_make_it_check.py [my_store.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
import importlib.util
import sys
from pathlib import Path

import chromadb
from chromadb.config import Settings

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_store.py"
client = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))


def new_col(name):
    if name in [c.name for c in client.list_collections()]:
        client.delete_collection(name)
    return client.create_collection(name, metadata={"hnsw:space": "cosine"}, embedding_function=None)


mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_store", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "add_chunks") and hasattr(mod, "search")
checks = [("my_store.py에 add_chunks와 search 함수가 있음", has)]
if has:
    col = new_col("check_store")
    mod.add_chunks(col, "ts", ["소켓", "챔버"], [[1, 0, 0], [0, 1, 0]])
    mod.add_chunks(col, "wp", ["니들", "척"], [[0.9, 0.1, 0], [0, 0, 1]])
    mod.add_chunks(col, "ts", ["소켓", "챔버"], [[1, 0, 0], [0, 1, 0]])          # 같은 문서를 한 번 더
    got = col.get(ids=["ts#000", "wp#001"])
    r = mod.search(col, [1, 0, 0], k=2)
    rs = mod.search(col, [1, 0, 0], k=2, source="wp")
    checks += [
        ("같은 문서를 두 번 넣어도 4개", col.count() == 4),
        ("id는 source#000 모양", sorted(got["ids"]) == ["ts#000", "wp#001"]),
        ("메타데이터 {'source', 'chunk'}", {"source": "wp", "chunk": 1} in got["metadatas"]),
        ("가까운 순서: 소켓, 니들", isinstance(r, list) and [x[1] for x in r] == ["소켓", "니들"]),
        ("유사도 = 1 - 거리 (소켓 1.0)", isinstance(r, list) and len(r) == 2 and r[0][0] == 1.0 and 0.9 < r[1][0] < 1),
        ("source='wp'이면 wp만", isinstance(rs, list) and [x[2]["source"] for x in rs] == ["wp", "wp"]),
        ("빈 컬렉션이면 []", mod.search(new_col("check_empty"), [1, 0, 0]) == []),
    ]
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) and has else "아직: X 표시된 항목을 확인하세요")
