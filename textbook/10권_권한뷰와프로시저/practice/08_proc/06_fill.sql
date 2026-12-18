-- 10권 · 2 실습 25 빈칸 완성: 부서 번호와 인상률(%)을 받아 그 부서 급여를 올리는 대신,
-- 원본 emp를 바꾸지 않도록 "인상 후 급여"를 조회만 하는 프로시저를 완성하세요. ( ___ 세 곳 )
drop procedure if exists study_raise_preview;
delimiter //
create procedure study_raise_preview(in p_deptno int, in p_rate int)
begin
    select ename, sal, round(sal * (1 + ___ / 100), 0) as new_sal
    from emp
    where deptno = ___
    order by sal desc;
end //
delimiter ;
___ study_raise_preview(20, 10);
