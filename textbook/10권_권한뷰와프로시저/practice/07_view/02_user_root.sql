-- 10권 · 2 실습 21 (root 전용) 조회만 가능한 사용자 만들기. root로 접속해 실행합니다.
create user 'viewer'@'localhost' identified by 'view1234';
grant select on python_schema.study_v_emp to 'viewer'@'localhost';
show grants for 'viewer'@'localhost';
-- 확인이 끝나면 권한을 회수하고 사용자를 지웁니다.
revoke select on python_schema.study_v_emp from 'viewer'@'localhost';
drop user 'viewer'@'localhost';
