# 42권 · 10 실습 3 비밀번호 대신 쓰는 SSH 열쇠 한 쌍 만들기 (연습용 폴더 _work 안에만, 끝나면 지움)
import shutil
from pathlib import Path

from remote_lib import HERE, KEYGEN, run

work = HERE / "_work"
shutil.rmtree(work, ignore_errors=True)
work.mkdir()
key = work / "study_landerpi"

# -t 종류  -f 파일 이름  -N 암호문(연습이라 빈칸)  -C 메모(보통 메일 주소, 연습용 주소를 씀)
run([KEYGEN, "-q", "-t", "ed25519", "-f", str(key), "-N", "", "-C", "learner@example.com"],
    'ssh-keygen -q -t ed25519 -f _work\\study_landerpi -N "" -C learner@example.com')
print()
print("만들어진 파일:", sorted(p.name for p in work.iterdir()))
priv = key.read_text().splitlines()
pub = key.with_suffix(".pub").read_text().split()
print("개인 열쇠(study_landerpi) 첫 줄:", priv[0], f"... 모두 {len(priv)}줄  <- 절대 남에게 주지 않음")
print("공개 열쇠(study_landerpi.pub) 칸:", pub[0], pub[1][:12] + "...", pub[2], " <- 로봇에 등록하는 쪽")
print()
run([KEYGEN, "-l", "-f", str(key.with_suffix(".pub"))], "ssh-keygen -l -f _work\\study_landerpi.pub")
shutil.rmtree(work)
print("\n(연습용 열쇠 폴더 _work를 지웠습니다)")
