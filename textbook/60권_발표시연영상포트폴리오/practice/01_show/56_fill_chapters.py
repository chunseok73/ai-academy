# 11 실습 56 · 빈칸 채우기: 시연 단계표에서 영상 챕터 글을 만들고 규칙을 검사 (11 실습 53의 마지막 부분)
# 유튜브 챕터 규칙: 첫 줄은 0:00, 시간은 커지는 순서, 챕터 3개 이상, 각 챕터 10초 이상
# ____ 여섯 곳을 채운 뒤  py 56_fill_check.py  로 확인합니다.


def mmss(sec):
    """초 -> '분:초' (초는 두 자리). 3600초 이상이면 '시:분:초'"""
    h, rest = divmod(sec, 3600)
    m, s = ____(rest, 60)                                            # (1) 몫과 나머지를 한 번에
    if h:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:____}"                                           # (2) 5초 -> '05'


def chapters(steps):
    """steps: [(이름, 초), ...] -> ['0:00 이름', ...]"""
    lines, t = [], 0
    for name, sec in steps:
        lines.append(f"{mmss(t)} {name}")
        t ____ sec                                                   # (3) 다음 챕터의 시작
    return lines


def to_sec(text):
    """'1:05' 또는 '1:02:03' -> 초"""
    total = 0
    for part in text.split(":"):
        total = total * ____ + int(part)                             # (4)
    return total


def problems(lines, video_sec):
    """챕터 글 목록과 영상 길이 -> 규칙을 어긴 곳 목록"""
    out = []
    starts = [to_sec(line.split()[0]) for line in lines]
    if len(lines) < 3:
        out.append("챕터가 3개보다 적음")
    if not starts or starts[0] ____ 0:                                # (5)
        out.append("첫 챕터가 0:00이 아님")
    ends = starts[1:] + [video_sec]
    for line, a, b in zip(lines, starts, ends):
        if b ____ a + 10:                                            # (6) 10초보다 짧으면
            out.append(f"10초보다 짧음: {line}")
    return out
