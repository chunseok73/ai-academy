# 6 실습 34 나의 분류 모델 만들기 함수
이 폴더에 my_model.py를 만들고 make_model(hidden) 함수를 작성합니다.
- hidden은 숨겨진 층의 뉴런 수 목록입니다. 예: [8], [64, 32]
- 입력 4개 → 숨겨진 Dense 층들(relu) → Dense(1, sigmoid)
- compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])까지 해서 돌려줍니다.
다 만들면 py 34_make_it_check.py 로 확인합니다.
