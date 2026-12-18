-- 07권 · 2 준비: root로 접속해 한 번만 실행합니다. (8/3 수업 순서)
-- PowerShell:  mysql -u root -p   (설치할 때 정한 root 비밀번호 입력)
create user 'scott'@'localhost' identified by 'tiger';
create database python_schema;
grant all privileges on python_schema.* to 'scott'@'localhost';
flush privileges;
