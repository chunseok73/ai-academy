# 11 실습 33 · 표 설계 검사 프로그램(schema_check.py) 직접 만들기

팀이 적은 표 설계(물리 모델)를 CSV로 받아, 자주 하는 실수를 찾고 CREATE TABLE을 실행할 순서를 정하는 **schema_check.py**를 01_db 폴더에 직접 만듭니다.

## CSV 모양

```
표,칸,형식,키
study_py_place,place_id,VARCHAR(10),PK
study_py_place,name,VARCHAR(20),
study_py_item,place_id,VARCHAR(10),FK>study_py_place.place_id
study_py_robot_now,robot_id,VARCHAR(10),"PK,FK>study_py_robot.robot_id"
...
```

키 칸은 비어 있거나, `PK`, `FK>표.칸`을 쉼표로 이어 적습니다. 예시 파일은 `py 33_make_it_check.py`를 한 번 실행하면 `_out/schema_base.csv`로 만들어집니다.

## 만들 것

사용법: `py schema_check.py 설계.csv`

1. 표는 파일에 처음 나온 순서대로 봅니다.
2. 표마다 문제를 이 순서로 찾습니다: 이름이 `study_py_`로 시작하지 않음 → `study_py_로 시작하지 않음`, 키에 PK가 있는 칸이 하나도 없음 → `기본 키 없음`, FK가 파일에 없는 표나 칸을 가리킴 → `없는 참조 표.칸`(칸 순서대로).
3. 표마다 한 줄씩 `study_py_item 칸 4개 문제 없음` 또는 `study_py_item 칸 4개 문제: 없는 참조 study_py_places.place_id`처럼 출력합니다. 문제가 여럿이면 `; `로 잇습니다.
4. 마지막 줄은 만드는 순서입니다. 참조하는 표(부모)가 모두 앞에 나온 표를 모아 이름 순서로 놓고, 이것을 되풀이합니다. 자기 자신을 가리키는 FK와 없는 참조는 순서에 셈하지 않습니다. `만드는 순서: study_py_place, study_py_robot, ...`
5. 더 놓을 수 있는 표가 없는데 남은 표가 있으면(서로 참조) 마지막 줄은 `만드는 순서: 정할 수 없음(서로 참조)`입니다.

## 확인 방법

```
py 33_make_it_check.py                    (01_db 폴더의 schema_check.py를 확인)
```

확인 스크립트는 설계 CSV 네 가지(교재 예시, 실수 세 가지, 서로 참조, 자기 자신 참조)로 여러분의 schema_check.py를 실행하고 출력 줄을 비교합니다.

## 힌트

- `tables.setdefault(표, []).append(...)`로 묶으면 처음 나온 순서가 지켜집니다(dict는 넣은 순서를 기억함).
- 부모가 모두 만들어졌는지: `parents[t] <= done` (집합의 부분집합 비교)
- 32번 빈칸 채우기의 `create_order`와 같은 생각입니다.
