# 59권(58권에서 가져옴) · VLLM이 돌려준 상자 좌표를 화면 픽셀로 (수업 12/03 vllm_navigation_transport.py 고친 곳을 함수로)
# 0~1 비율로 답하는 모델과 픽셀로 답하는 모델이 있어 둘 다 받습니다.


def to_pixels(box, w, h):
    """box [x1, y1, x2, y2] -> 픽셀 정수 [x1, y1, x2, y2]. 값이 모두 1 이하면 비율로 봄"""
    if len(box) != 4:
        raise ValueError("상자는 숫자 네 개")
    if max(box) <= 1.0:                       # 0~1 정규화 좌표
        px = [box[0] * w, box[1] * h, box[2] * w, box[3] * h]
    else:                                     # 픽셀 좌표로 답한 경우
        px = list(box)
    x1, y1, x2, y2 = (int(round(v)) for v in px)
    x1, x2 = sorted((max(0, min(w, x1)), max(0, min(w, x2))))   # 화면 밖은 가장자리로, 순서는 작은 것 먼저
    y1, y2 = sorted((max(0, min(h, y1)), max(0, min(h, y2))))
    return [x1, y1, x2, y2]
