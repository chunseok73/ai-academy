-- 09권 · 2 실습 19 해답
drop table if exists study_book;
create table study_book (
    id     int auto_increment primary key,
    title  varchar(50) not null,
    author varchar(20),
    stock  int default 1 check (stock >= 0)
);
insert into study_book (title, author, stock) values ('Python 입문', '김파이', 1), ('SQL 첫걸음', '이디비', 2);
insert into study_book (title, author) values ('Django 실습', '박웹');
update study_book set stock = stock - 1 where title = 'Python 입문';
select * from study_book where stock = 0;
update study_book set stock = -1 where title = 'SQL 첫걸음';
select * from study_book;
