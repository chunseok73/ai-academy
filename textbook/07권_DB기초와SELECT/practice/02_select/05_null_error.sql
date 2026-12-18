-- 07권 · 2 실습 5 결과 비교: NULL은 = 로 찾을 수 없습니다.
select ename, comm from emp where comm = null;
select ename, comm from emp where comm is null;
select ename, sal, comm, sal + comm, sal + ifnull(comm, 0) as total from emp where deptno = 30;
