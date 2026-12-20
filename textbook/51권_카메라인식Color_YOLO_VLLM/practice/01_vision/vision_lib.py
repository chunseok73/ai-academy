# 51권 · 카메라 인식 도우미 (Windows 파이썬): YOLO(이 PC), 비전 LLM(이 PC의 Ollama)
#   수업 12/07: 로봇의 yolo_node(ultralytics), 비전 Qwen qwen2.5vl:7b (텍스트 Qwen과 같은 주소 /v1/chat/completions)
import base64
import json
import os
import re
import time
import urllib.request
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "_out"
YOLO_DIR = Path(os.environ.get("STUDY_YOLO_DIR", HERE / "yolo_models"))   # yolo26n.pt, yolo11n.pt를 둔 폴더
os.environ.setdefault("YOLO_OFFLINE", "1")                     # ultralytics가 인터넷으로 사용 기록·새 버전 확인을 보내지 않게
os.environ.setdefault("YOLO_CONFIG_DIR", str(YOLO_DIR / "settings"))   # 설정 파일도 이 폴더에 (사용자 폴더에 만들지 않게)
OLLAMA = "http://localhost:11434/v1"
VLM_MODEL = os.environ.get("STUDY_VLM", "qwen2.5vl:3b")         # 수업은 7b. 이 PC 메모리에 맞춰 3b (10 실습 93 참고)


def load_rgb(path):
    """그림 파일 -> RGB 배열 (OpenCV는 BGR 순서로 읽으므로 바꿈). 한글 경로도 읽히게 imdecode 사용"""
    data = np.fromfile(str(path), np.uint8)
    return cv2.cvtColor(cv2.imdecode(data, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)


def save_rgb(rgb, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    ok, buf = cv2.imencode(Path(path).suffix, cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
    buf.tofile(str(path))
    return Path(path)


# ---------------------------------------------------------------- YOLO
_models = {}


def load_yolo(name="yolo26n"):
    """내려받아 둔 가중치 파일(.pt)을 읽음. 없으면 알려 주고 멈춤 (몰래 내려받지 않게)"""
    if name not in _models:
        path = YOLO_DIR / f"{name}.pt"
        if not path.exists():
            raise SystemExit(f"{path} 가 없습니다. README.md의 '모델 준비'를 보고 먼저 내려받으세요.")
        from ultralytics import YOLO                            # 무거운 라이브러리라 쓸 때 불러옴
        _models[name] = YOLO(str(path))
    return _models[name]


def yolo_detect(rgb, name="yolo26n", conf=0.5):
    """돌려줌: [{"name", "conf", "box": [x1, y1, x2, y2]}] (픽셀), 걸린 초"""
    model = load_yolo(name)
    t0 = time.perf_counter()
    r = model.predict(rgb[:, :, ::-1], conf=conf, verbose=False)[0]     # ultralytics는 배열을 BGR로 받음
    dt = time.perf_counter() - t0
    found = [{"name": r.names[int(c)], "conf": round(float(p), 2), "box": [round(float(v)) for v in b]}
             for c, p, b in zip(r.boxes.cls, r.boxes.conf, r.boxes.xyxy)]
    return found, dt


# ---------------------------------------------------------------- 비전 LLM (Ollama)
VLM_SIZE = (1036, 784)        # 이 PC의 qwen2.5vl은 640×480 그림을 이 크기로 키워서 봄 (10 실습 94에서 잼, 28의 배수)


def ask_vlm(rgb, question, size=None, model=VLM_MODEL, timeout=600):
    """그림 + 질문 -> 대답 글, 걸린 초, 보낸 그림 크기 (w, h). 수업과 같은 OpenAI 모양: content에 글과 그림(base64)
    size를 주면 그 크기로 바꿔 보냄 (모델이 보는 크기와 같게 해서, 상자 좌표를 되돌리기 쉽게)"""
    if size:
        rgb = cv2.resize(rgb, size)
    ok, png = cv2.imencode(".png", cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
    url = "data:image/png;base64," + base64.b64encode(png.tobytes()).decode()
    body = {"model": model, "temperature": 0, "seed": 42,
            "messages": [{"role": "user", "content": [
                {"type": "text", "text": question},
                {"type": "image_url", "image_url": {"url": url}}]}]}
    req = urllib.request.Request(OLLAMA + "/chat/completions", json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        text = json.load(r)["choices"][0]["message"]["content"]
    return text.strip(), time.perf_counter() - t0, (rgb.shape[1], rgb.shape[0])


def find_box(text):
    """대답에서 숫자 4개짜리 상자 [x1, y1, x2, y2]를 찾음. 없으면 None"""
    m = re.search(r"\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\]", text)
    return [float(v) for v in m.groups()] if m else None


def to_pixel(box, w, h, sent=None):
    """상자를 원래 그림(w×h)의 픽셀로. 수업 12/03: 모델에 따라 0~1 비율로도, 픽셀로도 답함
    sent: 픽셀로 답했을 때 그 픽셀이 어느 크기 그림의 것인지 (보낸 크기). 없으면 원래 그림과 같다고 봄"""
    if max(box) <= 1.0:                                         # 0~1 비율이면 그림 크기를 곱함 (수업 12/03 고친 코드)
        return [round(box[0] * w), round(box[1] * h), round(box[2] * w), round(box[3] * h)]
    sw, sh = sent or (w, h)
    return [round(box[0] * w / sw), round(box[1] * h / sh), round(box[2] * w / sw), round(box[3] * h / sh)]
