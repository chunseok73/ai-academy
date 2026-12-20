# 11 실습 32 정답 · 논리 모델(db_model.MODEL) -> 물리 모델 이름, 부모 표, 만드는 순서, CREATE 문
# 확인: py 32_fill_check.py ../answers/11_32_fill_answer.py
PREFIX = "study_py_"


def physical(name):
    """논리 이름 -> MariaDB 표 이름 (이미 붙어 있으면 그대로)"""
    return name if name.startswith(PREFIX) else PREFIX + name          # (1)


def parents(cols):
    """칸 목록 [(이름, 형식, 키), ...] -> 이 표가 참조하는 표 이름 집합 (자기 자신 제외는 하지 않음)"""
    out = set()
    for name, typ, key in cols:
        for k in key.split(","):
            if k.startswith("FK>"):
                out.add(k[3:].split(".")[0])                         # (2) 'place.place_id' -> 'place'
    return out


def create_order(model):
    """부모 표가 먼저 오도록 표 이름 순서를 정함. 순환이 있으면 ValueError"""
    done, order = set(), []
    while len(order) < len(model):
        ready = [t for t in model if t not in done and parents(model[t]) <= done]   # (3) 부모가 모두 만들어졌으면
        if not ready:                                                  # (4) 더 만들 수 있는 표가 없으면
            raise ValueError("서로 참조하는 표가 있음")
        for t in sorted(ready):
            done.add(t)
            order.append(t)
    return order


def create_sql(table, cols):
    """CREATE TABLE 문 한 개 (PK와 FK만, 형식은 논리 모델 그대로)"""
    lines = []
    for name, typ, key in cols:
        lines.append(f"  {name} {typ}" + (" PRIMARY KEY" if "PK" in key.split(",") else ""))
    for name, typ, key in cols:
        for k in key.split(","):
            if k.startswith("FK>"):
                t, c = k[3:].split(".")
                lines.append(f"  FOREIGN KEY ({name}) REFERENCES {physical(t)}({c})")   # (5)
    return f"CREATE TABLE {physical(table)} (\n" + ",\n".join(lines) + "\n)"        # (6) 줄 사이에 쉼표와 줄바꿈
