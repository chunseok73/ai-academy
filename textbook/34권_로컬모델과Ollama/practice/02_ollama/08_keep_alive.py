# 34권 · 8 실습 8 모델을 메모리에 올리고 내리기 (ollama ps, keep_alive)
from ollama_lib import SMALL, call, chat, gb, sec, unload_all


def show_ps(title):
    models = call("GET", "/api/ps")["models"]
    print(f"[{title}] 메모리에 올라간 모델 {len(models)}개")
    for m in models:
        gpu = m["size_vram"] / m["size"] * 100 if m["size"] else 0
        where = "100% CPU" if gpu == 0 else f"{100 - gpu:.0f}%/{gpu:.0f}% CPU/GPU"
        print(f"  {m['name']:16} {gb(m['size']):.1f}GB | {where} | 문맥 {m['context_length']} | 내릴 시각 {m['expires_at'][11:19]}")


unload_all()                                              # 실습을 위해 모두 내림 (keep_alive 0)
show_ps("처음")
q = "LOTO가 무엇인지 한 문장으로."
for n in (1, 2):
    r = chat(SMALL, q, num_predict=60, keep_alive="5m")
    print(f"\n{n}번째 호출: 불러오기 {sec(r['load_duration']):.2f}초, 전체 {sec(r['total_duration']):.2f}초")
    print("  답:", r["message"]["content"].strip()[:70])
print()
show_ps("호출 뒤")
call("POST", "/api/generate", {"model": SMALL, "keep_alive": 0})   # 바로 내리기
show_ps("keep_alive 0 뒤")
