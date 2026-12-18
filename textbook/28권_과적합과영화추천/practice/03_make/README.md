# 6 실습 43 나와 같은 그룹이 좋아한 영화 추천 함수
이 폴더에 my_recommend.py를 만들고 group_top(df, age, gender, k) 함수를 작성합니다.
- df에서 user_age == age, user_gender == gender인 행만 고릅니다.
- 영화 제목(title)마다 like의 평균(좋아요 비율)과 평가 수를 구하고, 평가가 10건 이상인 영화만 남깁니다.
- 좋아요 비율이 높은 순, 같으면 제목의 가나다(알파벳) 순으로 k개의 제목 목록(list)을 돌려줍니다.
다 만들면 py 43_make_it_check.py 로 확인합니다.
