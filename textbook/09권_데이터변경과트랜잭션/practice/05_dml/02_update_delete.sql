-- 09권 · 2 실습 15 수정과 삭제: WHERE를 먼저 SELECT로 확인한 뒤 바꿉니다.
select * from study_member where point < 100;
update study_member set point = point + 50 where point < 100;
select id, name, point from study_member;
update study_member set email = 'chulsoo@example.com' where name = '철수';
delete from study_member where name = '영희';
select * from study_member;
