-- 11권 · 2 실습 28 해답
select mb.name, r.rented_on,
       date_add(r.rented_on, interval 2 day) as due_on,
       datediff('2026-12-18', date_add(r.rented_on, interval 2 day)) as late_days,
       datediff('2026-12-18', date_add(r.rented_on, interval 2 day)) * 1000 as late_fee
from study_vs_rental r join study_vs_member mb on r.member_id = mb.member_id
where r.returned_on is null
  and '2026-12-18' > date_add(r.rented_on, interval 2 day);
