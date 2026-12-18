-- 08권 · 2 실습 13 해답
select d.loc, count(e.empno) as cnt, ifnull(sum(e.sal), 0) as total
from dept d left join emp e on d.deptno = e.deptno
group by d.loc
order by total desc;

select ename, deptno, sal from emp e
where sal > (select avg(sal) from emp where deptno = e.deptno)
order by deptno, sal desc;

select year(hiredate) as y, count(*) as cnt from emp group by year(hiredate) order by y;
