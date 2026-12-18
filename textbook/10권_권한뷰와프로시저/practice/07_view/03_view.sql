-- 10권 · 2 실습 22 뷰: 자주 쓰는 SELECT를 이름 붙여 저장한 가상 테이블
create or replace view study_v_emp as
select e.empno, e.ename, e.job, d.dname, d.loc
from emp e join dept d on e.deptno = d.deptno;

select * from study_v_emp where dname = 'SALES';

create or replace view study_v_dept_stat as
select deptno, count(*) as cnt, round(avg(sal), 1) as avg_sal
from emp group by deptno;

select * from study_v_dept_stat where avg_sal >= 2000;
show full tables where table_type = 'VIEW';
