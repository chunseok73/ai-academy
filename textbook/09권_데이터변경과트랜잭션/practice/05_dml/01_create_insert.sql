-- 09권 · 2 실습 14 테이블 만들고 행 추가하기 (교재 전용 테이블 study_member)
drop table if exists study_member;
create table study_member (
    id      int auto_increment primary key,
    name    varchar(20) not null,
    email   varchar(50),
    point   int default 0,
    joined  date
);
insert into study_member (name, email, point, joined) values ('민수', 'minsu@example.com', 100, '2026-12-01');
insert into study_member (name, email, joined) values ('지영', 'jiyoung@example.com', '2026-12-05');
insert into study_member (name, point, joined) values ('철수', 300, '2026-12-10'), ('영희', 50, '2026-12-11');
select * from study_member;
