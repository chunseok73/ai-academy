# 04권 · 1 실습 31 빈칸 완성: None을 알맞은 코드로 바꾸세요.
# 입금은 잔액을 늘리고, 출금은 잔액이 충분할 때만 줄이고 True, 부족하면 False를 돌려줍니다.
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = None          # 빈칸 1

    def withdraw(self, amount):
        if None:                     # 빈칸 2: 잔액이 부족한 경우
            return False
        self.balance -= amount
        return True

acc = Account("민수", 10000)
acc.deposit(5000)
print(acc.withdraw(12000), acc.balance)
print(acc.withdraw(5000), acc.balance)
