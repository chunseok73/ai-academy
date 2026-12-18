-- 08권 · 2 실습 12 해답
select d.dname, count(*) as cnt, round(avg(e.sal), 1) as avg_sal
from emp e join dept d on e.deptno = d.deptno
group by d.dname
having count(*) >= 4
order by avg_sal desc;
