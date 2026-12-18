-- 10권 · 2 실습 23 저장 프로시저: 여러 SQL을 이름 붙여 DB 안에 저장하고 call로 실행
drop procedure if exists study_dept_report;
drop procedure if exists study_count_job;

delimiter //
create procedure study_dept_report(in p_deptno int)
begin
    select ename, job, sal from emp where deptno = p_deptno order by sal desc;
    select count(*) as cnt, sum(sal) as total from emp where deptno = p_deptno;
end //

create procedure study_count_job(in p_job varchar(9), out p_cnt int)
begin
    select count(*) into p_cnt from emp where job = p_job;
end //
delimiter ;

call study_dept_report(10);
call study_count_job('SALESMAN', @cnt);
select @cnt as salesman_count;
