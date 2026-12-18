-- 09권 · 2 실습 18 빈칸 완성: 실습 14의 study_member에서
-- 1) 12월 5일 이후 가입한 회원의 포인트를 2배로   2) 이메일이 없는 회원을 삭제
-- 3) 두 변경을 한 트랜잭션으로 묶어 확정       ( ___ 를 채우세요 )
start transaction;
update study_member set point = ___ where joined >= '2026-12-05';
delete from study_member where email ___;
___;
select * from study_member;
