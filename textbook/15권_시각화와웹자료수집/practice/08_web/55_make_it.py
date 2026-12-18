# 15권 · 3 실습 55 예제를 가리고 만들기
# 연습 사이트의 price.html 1~2쪽 표를 모아 요약하고 CSV로 저장하세요.
# 요구사항
#   1. local_site의 start()로 연습 서버를 켭니다.
#   2. price.html?page=1과 page=2를 요청해 pd.read_html(StringIO(글자), header=0)[0]으로 읽고 합칩니다.
#      (글자는 응답.content.decode("utf-8"))
#   3. 빈 행을 지우고 날짜 오름차순으로 정렬합니다.
#   4. 행 수, 가장 높은 종가와 그 날짜, 종가 평균(정수로 반올림)을 출력합니다.
#   5. 이 파일 옆 output/prices.csv에 index 없이 utf-8-sig로 저장합니다.
# 성공 조건: "행 수: 20", "최고 종가: 59100 (2026.08.28)", "종가 평균: 55220", "저장: prices.csv True"

