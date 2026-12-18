# 04권 · 1 실습 31 해답
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

acc = Account("민수", 10000)
acc.deposit(5000)
print(acc.withdraw(12000), acc.balance)
print(acc.withdraw(5000), acc.balance)
