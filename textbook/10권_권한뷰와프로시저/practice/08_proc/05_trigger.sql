-- 10권 · 2 실습 24 트리거: 테이블이 바뀔 때 자동으로 실행되는 SQL
drop table if exists study_balance_log;
drop table if exists study_account;
create table study_account (name varchar(10) primary key, balance int not null);
create table study_balance_log (
    id int auto_increment primary key,
    name varchar(10), old_balance int, new_balance int,
    changed_at datetime default current_timestamp
);
insert into study_account values ('민수', 10000), ('지영', 5000);

delimiter //
create trigger study_trg_balance after update on study_account
for each row
begin
    if old.balance <> new.balance then
        insert into study_balance_log (name, old_balance, new_balance)
        values (new.name, old.balance, new.balance);
    end if;
end //
delimiter ;

update study_account set balance = balance - 3000 where name = '민수';
update study_account set balance = balance + 3000 where name = '지영';
update study_account set balance = balance where name = '지영';
select name, old_balance, new_balance from study_balance_log order by id;
