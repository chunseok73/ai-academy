-- 07권 · 2 실습 4 WHERE: 조건에 맞는 행만
select ename, sal, deptno from emp where deptno = 10;
select ename, sal from emp where sal between 1500 and 2500;
select ename, job from emp where job in ('MANAGER', 'ANALYST');
select ename from emp where ename like 'J%';
select ename, comm from emp where comm is not null;
select ename, job, sal from emp where job = 'SALESMAN' and sal >= 1500;
