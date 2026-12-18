# 16권 · 4 실습 8 예제를 가리고 만들기
# mini_web의 start()로 연습 서버를 켜고 /chart/chart_data/ 를 요청해 지역별 인원을 요약하세요.
# 요구사항
#   1. 상태 코드와 Content-Type을 출력합니다.
#   2. 응답 JSON의 labels와 data를 짝지어 "서울시 4명"처럼 한 줄씩 출력합니다.
#   3. 합계와 가장 많은 지역을 출력합니다.
#   4. 상태 코드가 200이 아니면 raise_for_status()로 오류를 냅니다.
# 성공 조건: "상태: 200 application/json; charset=utf-8", 다섯 줄(서울시 4명 … 인천시 1명),
#            "합계: 10명", "가장 많은 지역: 서울시"

