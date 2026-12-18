-- 07권 · 2 실습 5 ORDER BY와 LIMIT: 정렬하고 앞에서부터 몇 개만
select ename, sal from emp order by sal desc limit 5;
select deptno, ename, sal from emp order by deptno asc, sal desc;
