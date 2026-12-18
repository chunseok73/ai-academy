-- 08권 · 2 실습 10 조인: 두 테이블을 공통 열로 이어 붙이기
select e.ename, e.deptno, d.dname, d.loc
from emp e join dept d on e.deptno = d.deptno
where e.sal >= 2500
order by e.sal desc;

select d.deptno, d.dname, count(e.empno) as cnt
from dept d left join emp e on d.deptno = e.deptno
group by d.deptno, d.dname;

select e.ename as 사원, m.ename as 상사
from emp e left join emp m on e.mgr = m.empno
where e.deptno = 20;

select e.ename, e.sal, s.grade
from emp e join salgrade s on e.sal between s.losal and s.hisal
where e.deptno = 10;
