class Score:
    def __init__(self, value=0):
        self.value = value

    def __str__(self):
        return f"Score: {self.value}"

    def __eq__(self, other):
        return self.value == other.value


score1 = Score(20)
score2 = Score(10)
score3 = Score(20)

print(score1, score2)
print(score1 == score2)
print(score1 == score3)
