# 02권 · 1 실습 12 and or not: 할인 조건을 여러 개 묶습니다.
is_member = True
is_weekday = False
has_coupon = True

print("회원이면서 평일:", is_member and is_weekday)
print("회원이거나 쿠폰 있음:", is_member or has_coupon)
print("평일이 아님:", not is_weekday)

if (is_member and is_weekday) or has_coupon:
    print("10% 할인을 적용합니다.")
else:
    print("할인 대상이 아닙니다.")
