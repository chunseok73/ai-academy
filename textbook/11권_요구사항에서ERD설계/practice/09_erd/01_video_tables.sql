-- 11권 · 2 실습 27 비디오샵 요구사항을 테이블로 (수업 설계예를 교재용으로 줄인 버전)
drop table if exists study_vs_rental;
drop table if exists study_vs_tape;
drop table if exists study_vs_movie;
drop table if exists study_vs_member;

create table study_vs_member (
    member_id int auto_increment primary key,
    name      varchar(20) not null,
    phone     varchar(20) not null unique,
    point     int not null default 0
);
create table study_vs_movie (
    movie_id  int auto_increment primary key,
    title     varchar(50) not null,
    genre     varchar(10) not null,
    grade     varchar(10) not null,
    director  varchar(20)
);
create table study_vs_tape (
    tape_id   int auto_increment primary key,
    movie_id  int not null,
    damaged   char(1) not null default 'N' check (damaged in ('Y', 'N')),
    foreign key (movie_id) references study_vs_movie(movie_id)
);
create table study_vs_rental (
    rental_id   int auto_increment primary key,
    member_id   int not null,
    tape_id     int not null,
    rented_on   date not null,
    returned_on date,
    late_fee    int not null default 0,
    foreign key (member_id) references study_vs_member(member_id),
    foreign key (tape_id) references study_vs_tape(tape_id)
);

insert into study_vs_member (name, phone) values ('민수', '010-1111-0001'), ('지영', '010-1111-0002'), ('철수', '010-1111-0003');
insert into study_vs_movie (title, genre, grade, director) values
 ('별의 여행', 'SF', '12세', '김감독'), ('웃음 가게', '코미디', '전체', '이감독'), ('밤의 추적', '스릴러', '15세', '박감독');
insert into study_vs_tape (movie_id) values (1), (1), (2), (3);
insert into study_vs_rental (member_id, tape_id, rented_on, returned_on) values
 (1, 1, '2026-12-01', '2026-12-03'), (2, 3, '2026-12-05', '2026-12-06'),
 (1, 2, '2026-12-10', null), (3, 4, '2026-12-16', null), (2, 1, '2026-12-15', '2026-12-16');

select m.title, count(r.rental_id) as rent_count
from study_vs_movie m
left join study_vs_tape t on m.movie_id = t.movie_id
left join study_vs_rental r on t.tape_id = r.tape_id
group by m.movie_id, m.title
order by rent_count desc;

select mb.name, mv.title, r.rented_on
from study_vs_rental r
join study_vs_member mb on r.member_id = mb.member_id
join study_vs_tape t on r.tape_id = t.tape_id
join study_vs_movie mv on t.movie_id = mv.movie_id
where r.returned_on is null;
