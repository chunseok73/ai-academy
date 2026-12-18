-- 08권 · 2 실습 8 단일행 함수: 행마다 하나의 결과
select ename, lower(ename), length(ename), substr(ename, 1, 3) from emp where deptno = 10;
select ename, sal, round(sal / 12, 1) as month_avg, truncate(sal / 12, 0) as month_floor from emp where deptno = 10;
select ename, hiredate, year(hiredate), datediff('2026-12-18', hiredate) div 365 as years from emp where deptno = 10;
select ename, sal, if(sal >= 3000, '높음', '보통') as level,
       case when sal >= 3000 then 'A' when sal >= 1500 then 'B' else 'C' end as grade
from emp where deptno = 20;
