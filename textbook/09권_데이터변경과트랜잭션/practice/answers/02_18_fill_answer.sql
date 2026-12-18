-- 09권 · 2 실습 18 해답 (실습 14, 15를 실행한 상태에서)
start transaction;
update study_member set point = point * 2 where joined >= '2026-12-05';
delete from study_member where email is null;
commit;
select * from study_member;
