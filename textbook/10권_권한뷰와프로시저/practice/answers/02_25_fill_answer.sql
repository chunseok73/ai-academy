-- 10권 · 2 실습 25 해답
drop procedure if exists study_raise_preview;
delimiter //
create procedure study_raise_preview(in p_deptno int, in p_rate int)
begin
    select ename, sal, round(sal * (1 + p_rate / 100), 0) as new_sal
    from emp
    where deptno = p_deptno
    order by sal desc;
end //
delimiter ;
call study_raise_preview(20, 10);
