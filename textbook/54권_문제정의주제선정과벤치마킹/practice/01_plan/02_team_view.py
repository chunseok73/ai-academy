# 11 실습 2 · 팀원의 생각이 얼마나 다른가: 주제마다 팀원 총점의 평균과 흩어짐(표준편차), 가장 다른 사람 찾기
# 그리고 가중치를 바꾸면 1위가 바뀌는지(민감도)
import statistics

from plan_data import CRITERIA, SCORES

names = list(CRITERIA)
base = [w for _, w in CRITERIA.values()]


def person_total(row, weights):
    return sum(s * w for s, w in zip(row, weights))


print("주제별 팀원 총점")
for topic, rows in SCORES.items():
    totals = [person_total(r, base) for r in rows]
    mean, sd = statistics.mean(totals), statistics.stdev(totals)
    far = max(range(len(totals)), key=lambda i: abs(totals[i] - mean))
    who = "ABCDEFG"[far]
    flag = "  <- 의견이 갈림, 이야기 필요" if sd >= 0.4 else ""
    print(f"  {topic:16} 평균 {mean:.2f}  표준편차 {sd:.2f}  가장 다른 팀원 {who}({totals[far]:.2f}){flag}")


def ranking(weights):
    avg = {t: statistics.mean(person_total(r, weights) for r in rows) for t, rows in SCORES.items()}
    return sorted(avg, key=lambda t: -avg[t]), avg


print("\n가중치를 바꾸면")
cases = {"기본": base,
         "포트폴리오 중시 (0.10 -> 0.40)": [0.2, 0.15, 0.15, 0.4, 0.1],
         "기간 무시 (기간 안 0)": [0.4, 0.35, 0.0, 0.15, 0.1],
         "모두 같게 (0.2씩)": [0.2] * 5}
for name, w in cases.items():
    order, avg = ranking(w)
    print(f"  {name:28} 1위 {order[0]}({avg[order[0]]:.2f}), 2위 {order[1]}({avg[order[1]]:.2f})")
