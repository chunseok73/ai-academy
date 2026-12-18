-- 07권 · 2 실습 6 해답
select ename, job, sal
from emp
where deptno = 30 and sal >= 1500
order by sal desc;
