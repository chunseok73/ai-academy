# 15권 · 3 실습 48 예제를 가리고 만들기
# data/data.csv로 그림 한 장(1행 2열)을 만들고 output/my_chart.png로 저장하세요.
# 요구사항
#   1. 왼쪽 칸: Duration(x)과 Calories(y)의 산점도, 제목 "시간과 열량"
#   2. 오른쪽 칸: Pulse의 히스토그램(bins=10), 제목 "맥박 분포"
#   3. 전체 제목 "운동 기록 요약", 한글 글꼴 지정
#   4. show보다 먼저 savefig로 이 파일 옆 output/my_chart.png에 저장
#   5. Duration과 Calories의 상관계수를 소수 둘째 자리까지 출력
# 성공 조건: "저장: my_chart.png True", "Duration-Calories 상관계수: 0.92"가 출력되고 두 칸짜리 그림이 보입니다.

