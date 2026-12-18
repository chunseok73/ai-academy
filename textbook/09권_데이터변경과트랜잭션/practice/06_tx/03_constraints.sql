-- 09권 · 2 실습 16 제약조건: 잘못된 데이터를 DB가 막아 줍니다. (일부 문장은 일부러 오류)
drop table if exists study_order;
drop table if exists study_customer;
create table study_customer (
    id    int primary key,
    name  varchar(20) not null,
    email varchar(50) unique,
    age   int check (age >= 0)
);
create table study_order (
    order_id    int auto_increment primary key,
    customer_id int not null,
    amount      int not null,
    constraint fk_study_order_customer foreign key (customer_id) references study_customer(id)
);
insert into study_customer values (1, '민수', 'minsu@example.com', 20);
insert into study_customer values (1, '지영', 'jy@example.com', 22);
insert into study_customer values (2, null, 'x@example.com', 30);
insert into study_customer values (3, '철수', 'minsu@example.com', 25);
insert into study_customer values (4, '영희', 'yh@example.com', -5);
insert into study_order (customer_id, amount) values (1, 15000);
insert into study_order (customer_id, amount) values (9, 5000);
delete from study_customer where id = 1;
select * from study_customer;
select * from study_order;
