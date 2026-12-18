-- 09권 · 2 실습 17 트랜잭션: 여러 변경을 한 묶음으로. rollback이면 모두 취소, commit이면 모두 확정
drop table if exists study_account;
create table study_account (name varchar(10) primary key, balance int not null check (balance >= 0));
insert into study_account values ('민수', 10000), ('지영', 5000);

start transaction;
update study_account set balance = balance - 3000 where name = '민수';
update study_account set balance = balance + 3000 where name = '지영';
select * from study_account;
rollback;
select * from study_account;

start transaction;
update study_account set balance = balance - 3000 where name = '민수';
update study_account set balance = balance + 3000 where name = '지영';
commit;
select * from study_account;
