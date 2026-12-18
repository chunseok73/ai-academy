# 27권 · 6 실습 34 확인 스크립트: my_model.py의 make_model(hidden)을 검사합니다
# 사용법: py 34_make_it_check.py [my_model.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
import importlib.util
import sys
from pathlib import Path

import numpy as np

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_model.py"
mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_model", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

checks = []
m = mod.make_model([8]) if mod is not None and hasattr(mod, "make_model") else None
checks.append(("my_model.py의 make_model(hidden)이 모델을 돌려줌", m is not None))
dense = [l for l in m.layers] if m is not None else []
checks.append(("입력 4개, 숨겨진 Dense(8, relu), 출력 Dense(1, sigmoid)",
               m is not None and m.input_shape == (None, 4) and len(dense) == 2
               and dense[0].units == 8 and dense[0].activation.__name__ == "relu"
               and dense[1].units == 1 and dense[1].activation.__name__ == "sigmoid"))
checks.append(("compile에 binary_crossentropy와 accuracy",
               m is not None and m.loss == "binary_crossentropy"
               and "accuracy" in str(m.get_compile_config())))
m2 = mod.make_model([64, 32]) if m is not None else None
checks.append(("make_model([64, 32])의 파라미터 수 2433",
               m2 is not None and m2.count_params() == 2433))
ok_xor = False
if m is not None:
    import tensorflow as tf
    tf.keras.utils.set_random_seed(42)
    X = np.array([[0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 0], [1, 1, 0, 0]], dtype="float32")
    y = np.array([0, 1, 1, 0])
    mx = mod.make_model([8])
    mx.optimizer.learning_rate.assign(0.05)
    mx.fit(np.tile(X, (100, 1)), np.tile(y, 100), epochs=3, batch_size=4, verbose=0)
    ok_xor = ((mx.predict(X, verbose=0).ravel() >= 0.5).astype(int) == y).all()
checks.append(("XOR 네 개를 300번 고친 뒤 모두 맞힘", bool(ok_xor)))

for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) else "아직: X 표시된 항목을 확인하세요")
