-- 11권 · 2 실습 29 해답 예시 (설계는 여러 답이 가능합니다)
drop table if exists study_lib_loan;
drop table if exists study_lib_copy;
drop table if exists study_lib_book;
drop table if exists study_lib_member;

create table study_lib_member (
    member_id int auto_increment primary key,
    name      varchar(20) not null,
    phone     varchar(20) not null unique
);
create table study_lib_book (
    book_id   int auto_increment primary key,
    title     varchar(100) not null,
    author    varchar(50) not null,
    pub_year  int
);
create table study_lib_copy (
    copy_id   int auto_increment primary key,
    book_id   int not null,
    foreign key (book_id) references study_lib_book(book_id)
);
create table study_lib_loan (
    loan_id     int auto_increment primary key,
    member_id   int not null,
    copy_id     int not null,
    loaned_on   date not null,
    due_on      date not null,
    returned_on date,
    foreign key (member_id) references study_lib_member(member_id),
    foreign key (copy_id) references study_lib_copy(copy_id)
);

insert into study_lib_member (name, phone) values ('민수', '010-2222-0001'), ('지영', '010-2222-0002');
insert into study_lib_book (title, author, pub_year) values ('Python 입문', '김파이', 2024), ('SQL 첫걸음', '이디비', 2023);
insert into study_lib_copy (book_id) values (1), (1), (2);
insert into study_lib_loan (member_id, copy_id, loaned_on, due_on, returned_on) values
 (1, 1, '2026-11-20', date_add('2026-11-20', interval 14 day), '2026-12-01'),
 (2, 2, '2026-12-10', date_add('2026-12-10', interval 14 day), null),
 (1, 3, '2026-12-12', date_add('2026-12-12', interval 14 day), null),
 (2, 1, '2026-12-03', date_add('2026-12-03', interval 14 day), '2026-12-15');

select b.title, count(l.loan_id) as loan_count
from study_lib_book b
left join study_lib_copy c on b.book_id = c.book_id
left join study_lib_loan l on c.copy_id = l.copy_id
group by b.book_id, b.title
order by loan_count desc;

select m.name, b.title, l.copy_id, l.due_on
from study_lib_loan l
join study_lib_member m on l.member_id = m.member_id
join study_lib_copy c on l.copy_id = c.copy_id
join study_lib_book b on c.book_id = b.book_id
where l.returned_on is null
order by l.due_on;
