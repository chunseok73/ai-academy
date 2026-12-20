# 11 실습 49 · 두 PC의 환경 비교기(env_diff.py) 직접 만들기

"제 PC에서는 되는데요"를 줄이려면, 되는 PC와 안 되는 PC의 환경을 나란히 놓고 **다른 곳만** 봐야 합니다. 11 실습 42가 만든 `_out/env.json`과 다른 PC의 같은 모양 파일을 비교하는 **env_diff.py**를 01_repro 폴더에 만듭니다.

## env.json 모양

```json
{"os": "Windows 11", "python": "3.14.5",
 "packages": {"fastapi": "0.168.3", "httpx": "0.29.0"},
 "ports": {"3306": true, "11434": true}}
```

예제로 `env_other.json`(가상의 다른 PC)을 함께 둡니다.

## 만들 것

함수 `diff_env(a, b)` 하나를 만듭니다. a, b는 위 모양의 dict이고, **다른 곳만** 다음 튜플의 목록으로 돌려줍니다.

```
(종류, 이름, a의 값, b의 값)
```

1. 종류는 `"os"`, `"python"`, `"package"`, `"port"` 넷입니다. os와 python은 이름도 종류와 같게 씁니다.
2. 한쪽에만 있는 패키지나 포트는 없는 쪽 값을 `"없음"`으로 씁니다. 패키지 값이 `"없음"`인 것도 없는 것으로 봅니다.
3. 순서는 os, python, package(이름순), port(이름순)입니다.
4. 두 환경이 같으면 빈 목록입니다.
5. `py env_diff.py`로 직접 실행하면 `_out/env.json`과 `env_other.json`을 비교해 표로 찍습니다.

## 확인 방법

```
py 42_env_report.py        (먼저 _out/env.json을 만듦)
py 49_make_it_check.py     (01_repro 폴더의 env_diff.py를 확인)
```

## 힌트

- 패키지 이름 전체는 `sorted(set(a["packages"]) | set(b["packages"]))`로 얻습니다.
- 없는 값은 `a["packages"].get(name, "없음")`처럼 꺼냅니다.
- 포트 값 true/false도 그대로 비교하면 됩니다.
- 비교할 때는 `"없음"`과 진짜 없는 것을 같게 만들어 두면 규칙 2가 저절로 됩니다.
