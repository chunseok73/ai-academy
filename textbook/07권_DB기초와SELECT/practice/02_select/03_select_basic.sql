-- 07권 · 2 실습 3 SELECT 기본: 필요한 열만, 계산한 열, 별명, 중복 제거
select ename, job, sal from emp;
select ename, sal, sal * 12 as year_sal from emp;
select distinct job from emp;
