-- 10권 · 2 실습 26 해답
create or replace view study_v_emp_grade as
select e.ename, d.dname, e.sal, s.grade
from emp e
join dept d on e.deptno = d.deptno
join salgrade s on e.sal between s.losal and s.hisal;

select * from study_v_emp_grade where grade >= 4 order by sal desc;

drop procedure if exists study_avg_job;
delimiter //
create procedure study_avg_job(in p_job varchar(9), out p_avg decimal(7,2))
begin
    select avg(sal) into p_avg from emp where job = p_job;
end //
delimiter ;
call study_avg_job('MANAGER', @avg);
select @avg as manager_avg;
