# 28권 · 6 실습 39 TensorBoard 기록 남기고 읽기(수업 tf06)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import shutil
import tempfile
from pathlib import Path
import tensorflow as tf
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator
from movie_prep import split_like

tf.keras.utils.set_random_seed(42)
X_train, X_test, y_train, y_test, prep, train_df = split_like()


def make_model():
    model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    return model


# (가) 한글이 들어 있는 이 실습 폴더 아래에 기록하면?
bad = Path(__file__).parent / "logs"
try:
    make_model().fit(X_train, y_train, epochs=1, verbose=0, validation_split=0.2,
                     callbacks=[tf.keras.callbacks.TensorBoard(log_dir=str(bad / "run1"))])
    print("(가) 실습 폴더에 기록: 성공")
except Exception as e:
    print("(가) 실습 폴더에 기록: 실패", type(e).__name__)
finally:
    shutil.rmtree(bad, ignore_errors=True)

# (나) 영문·숫자로만 된 경로(임시 폴더)에 기록 (수업은 logs/날짜-시각 폴더)
log_dir = Path(tempfile.gettempdir()) / "study_py_tflogs" / "run1"
shutil.rmtree(log_dir, ignore_errors=True)
print("(나) 기록 경로가 영문·숫자로만 되어 있나:", str(log_dir).isascii())
tf.keras.utils.set_random_seed(42)
tensorboard_cb = tf.keras.callbacks.TensorBoard(log_dir=str(log_dir))
make_model().fit(X_train, y_train, epochs=5, batch_size=64, verbose=0,
                 validation_split=0.2, callbacks=[tensorboard_cb])

print("(1) 기록 폴더:", sorted(p.name for p in log_dir.iterdir()))
for part in ["train", "validation"]:
    ea = EventAccumulator(str(log_dir / part))
    ea.Reload()
    print(f"(2) {part} 기록 이름:", [t for t in ea.Tags()["tensors"] if t.startswith("epoch_")])
    loss = [float(tf.make_ndarray(e.tensor_proto)) for e in ea.Tensors("epoch_loss")]
    print(f"(3) {part} epoch_loss:", [round(v, 4) for v in loss])
