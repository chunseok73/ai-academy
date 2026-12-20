# 51권 · 10 실습 94 비전 LLM에게 말로 묻기: "빨간 큐브는 어디?" -> 상자 (수업 12/07 qwen2.5vl, 12/03 상자 좌표 고치기)
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from color_lib import color_detect, make_scene
from vision_lib import VLM_MODEL, VLM_SIZE, ask_vlm, find_box, to_pixel

Q = 'Find the red cube. Answer only JSON: {"bbox_2d": [x1, y1, x2, y2]}'


def iou(a, b):
    """두 상자가 겹치는 정도: 겹친 넓이 ÷ 합친 넓이 (1이면 똑같고 0이면 안 겹침)"""
    w = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return w * h / (area(a) + area(b) - w * h)


rgb = make_scene()
H, W = rgb.shape[:2]
red = color_detect(rgb, [{"color_name": "red", "detect_type": "rect"}])[0]
truth = [red["x"] - red["width"] // 2, red["y"] - red["height"] // 2, red["x"] + red["width"] // 2, red["y"] + red["height"] // 2]
print(f"모델 {VLM_MODEL}, 질문: {Q}")
print("색으로 찾은 빨간 큐브 상자(정답으로 씀):", truth)

boxes = {}
for label, size in [("A 640×480 그대로", None), (f"B {VLM_SIZE[0]}×{VLM_SIZE[1]}로 키워 보냄", VLM_SIZE)]:
    text, sec, sent = ask_vlm(rgb, Q, size=size)
    raw = find_box(text)
    print(f"--- {label} ({sec:.0f}초)")
    print("  대답:", text.replace("\n", " "))
    if raw is None:
        print("  상자를 찾지 못함")
        continue
    px = to_pixel(raw, W, H, sent)                              # 보낸 크기의 픽셀 -> 640×480 픽셀
    boxes[label] = px
    print(f"  보낸 그림 {sent[0]}×{sent[1]} 기준 {raw} -> 640×480 픽셀 {px}, 정답과 겹침 {iou(px, truth):.2f}")

text, sec, sent = ask_vlm(rgb, "이 그림에 무엇이 보이는지 한국어 한 문장으로 말해 줘.")
print(f"--- 설명 ({sec:.0f}초): {text}")

plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(6.4, 4.8))
ax.imshow(rgb)
for (label, b), color, style in zip([("색으로 찾은 것", truth)] + list(boxes.items()), ["lime", "red", "yellow"], ["-", "--", "-"]):
    ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fill=False, color=color, lw=2, ls=style, label=label))
ax.legend(loc="upper left", fontsize=9)
ax.set_title("비전 LLM이 알려 준 빨간 큐브 상자", fontsize=10)
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
fig.tight_layout()
plt.show()
