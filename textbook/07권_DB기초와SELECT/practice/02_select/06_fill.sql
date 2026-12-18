-- 07권 · 2 실습 6 빈칸 완성: ___ 세 곳을 채우세요.
-- 30번 부서에서 급여가 1500 이상인 사원의 이름, 직무, 급여를 급여가 높은 순으로
select ename, job, sal
from emp
where deptno = 30 ___ sal >= 1500
order by ___ ___;
