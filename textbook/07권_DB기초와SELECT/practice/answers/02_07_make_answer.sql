-- 07권 · 2 실습 7 해답
select ename, hiredate from emp
where hiredate between '1981-01-01' and '1981-12-31'
order by hiredate;

select ename, deptno from emp where ename like '%A%';

select ename, sal * 12 + ifnull(comm, 0) as year_pay
from emp
order by year_pay desc
limit 3;
