# 26권 · 6 실습 19 학습 곡선: loss와 val_loss
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import matplotlib.pyplot as plt
import tensorflow as tf
from sklearn.model_selection import train_test_split
from movie_prep import load, make_prep, to_X

plt.rcParams["font.family"] = "Malgun Gothic"
tf.keras.utils.set_random_seed(42)
df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
prep = make_prep(train_df)                       # 전처리 정보는 학습 데이터로만
X_train, y_train = to_X(train_df, prep), train_df["rating"].values
X_test, y_test = to_X(test_df, prep), test_df["rating"].values

model = tf.keras.Sequential([tf.keras.Input(shape=(4,)), tf.keras.layers.Dense(1)])
model.compile(optimizer="adam", loss="mse", metrics=["mae"])
hist = model.fit(X_train, y_train, epochs=10, batch_size=64, verbose=0,
                 validation_split=0.2)           # 학습 데이터의 뒤 20%를 검증용으로 떼어 둠
h = hist.history
print("epoch   loss  val_loss    mae  val_mae")
for e in range(10):
    print(f"{e + 1:5d} {h['loss'][e]:6.3f} {h['val_loss'][e]:9.3f} {h['mae'][e]:6.3f} {h['val_mae'][e]:8.3f}")

plt.figure(figsize=(6, 2.8))
plt.plot(range(1, 11), h["loss"], "o-", label="loss (학습)")
plt.plot(range(1, 11), h["val_loss"], "s--", label="val_loss (검증)")
plt.xlabel("epoch")
plt.ylabel("MSE")
plt.title("학습 곡선")
plt.legend()
plt.show()
