-- 08권 · 2 실습 12 빈칸 완성: 부서 이름별 사원 수와 평균 급여(소수 첫째 자리)를,
-- 사원 수가 4명 이상인 부서만 평균 급여가 높은 순으로 ( ___ 네 곳을 채우세요 )
select d.dname, count(*) as cnt, round(avg(e.sal), 1) as avg_sal
from emp e join dept d on e.deptno = ___
group by ___
___ count(*) >= 4
order by ___ desc;
