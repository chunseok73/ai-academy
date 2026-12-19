# 31권 · 7 실습 25 해답: 겹치게 자르는 청킹 함수
def chunking(text, size, overlap):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start : start + size])      # 빈칸 1: start부터 size글자
        start += size - overlap                        # 빈칸 2: overlap만큼 겹치게
    return chunks


text = "가나다라마바사아자차카타파하"                     # 14글자
print(chunking(text, 5, 2))
