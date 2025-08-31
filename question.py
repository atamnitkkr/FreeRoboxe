import random

class Question:
    def __init__(self, level=1, bonus=False):
        self.level = level
        self.bonus = bonus
        self.question, self.answer, self.choices = self.generate()

    def generate(self):
        if self.bonus:
            op = random.choice(['*', '/'])
            if op == '*':
                a, b = random.randint(2, 10), random.randint(2, 10)
                answer = a * b
            else:
                b = random.randint(2, 10)
                answer = random.randint(2, 10)
                a = answer * b
            question = f"{a} {op} {b} = ?"
            choices = [answer,
                       answer + random.randint(1, 5),
                       answer - random.randint(1, 5),
                       answer + random.randint(-3, 3)]
        else:
            op = random.choice(['+', '-'])
            if op == '+':
                a, b = random.randint(1, 20 * self.level), random.randint(1, 20 * self.level)
                answer = a + b
            else:
                a, b = random.randint(10 * self.level, 20 * self.level), random.randint(1, 10 * self.level)
                answer = a - b
            question = f"{a} {op} {b} = ?"
            choices = [answer,
                       answer + random.randint(1, 5),
                       answer - random.randint(1, 5),
                       answer + random.randint(-3, 3)]
        random.shuffle(choices)
        return question, answer, choices
