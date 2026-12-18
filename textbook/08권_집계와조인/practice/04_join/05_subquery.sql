-- 08권 · 2 실습 11 서브쿼리: 쿼리 안의 쿼리
select ename, sal from emp where sal > (select avg(sal) from emp) order by sal desc;
select ename, deptno from emp where deptno in (select deptno from dept where loc = 'DALLAS');
select ename, deptno, sal from emp e
where sal = (select max(sal) from emp where deptno = e.deptno)
order by deptno;
