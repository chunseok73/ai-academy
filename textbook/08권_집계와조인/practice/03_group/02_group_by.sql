-- 08권 · 2 실습 9 집계 함수와 GROUP BY: 여러 행을 묶어 하나의 결과
select count(*), count(comm), sum(sal), avg(sal), max(sal), min(sal) from emp;
select deptno, count(*) as cnt, round(avg(sal), 1) as avg_sal, max(sal) from emp group by deptno;
select deptno, job, count(*) from emp group by deptno, job order by deptno, job;
select deptno, round(avg(sal), 1) as avg_sal from emp group by deptno having avg(sal) >= 2000;
