-- 08권 · 2 실습 9 오류 읽기: WHERE에는 집계 함수를 쓸 수 없습니다.
select deptno, avg(sal) from emp where avg(sal) >= 2000 group by deptno;
