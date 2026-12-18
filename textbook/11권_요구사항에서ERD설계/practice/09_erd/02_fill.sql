-- 11권 · 2 실습 28 빈칸 완성: 2026-12-18 기준 연체 목록 (대여일 + 2일이 반납 기한, 아직 반납 안 함)
-- 연체 일수와 연체료(하루 1000원)를 함께 보여 주세요. ( ___ 세 곳 )
select mb.name, r.rented_on,
       date_add(r.rented_on, interval ___ day) as due_on,
       datediff('2026-12-18', date_add(r.rented_on, interval 2 day)) as late_days,
       datediff('2026-12-18', date_add(r.rented_on, interval 2 day)) * ___ as late_fee
from study_vs_rental r join study_vs_member mb on r.member_id = mb.member_id
where r.returned_on is null
  and '2026-12-18' > ___;
