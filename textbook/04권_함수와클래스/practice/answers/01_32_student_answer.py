# 04권 · 1 실습 32 해답
class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def average(self):
        if len(self.scores) == 0:
            return 0
        return sum(self.scores) / len(self.scores)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        return "D"

s = Student("민수")
for x in [88, 92, 79]:
    s.add_score(x)
print(s.name, s.scores, round(s.average(), 1), s.grade())
print(Student("지영").average())
