# 51권 · 10 실습 89 color_detect: 찾을 색과 모양을 정하면 가운데 점과 크기를 알려 줌 (수업 12/07 set_param, color_info)
import time

from color_lib import color_detect, make_scene

rgb = make_scene()
for targets in ([{"color_name": "red", "detect_type": "rect"}],
                [{"color_name": "red", "detect_type": "rect"}, {"color_name": "blue", "detect_type": "circle"}],
                [{"color_name": "blue", "detect_type": "rect"}],
                [{"color_name": "green", "detect_type": "circle"}, {"color_name": "yellow", "detect_type": "rect"}]):
    print("찾을 것:", [(t["color_name"], t["detect_type"]) for t in targets])
    for f in color_detect(rgb, targets):
        print("  ", f)

t0 = time.perf_counter()
n = 50
for i in range(n):
    color_detect(make_scene(seed=i), [{"color_name": "red", "detect_type": "rect"}, {"color_name": "blue", "detect_type": "circle"}])
sec = (time.perf_counter() - t0) / n
print(f"한 장에 {sec * 1000:.1f}ms (그림 만들기 포함) -> 1초에 약 {1 / sec:.0f}장까지")
