class Score:
    def __init__(self, value=0):
        self.value = value

    # TODO: Add __str__ so print() shows "Score: <value>"

    # TODO: Add __eq__ so two scores are equal when their values are equal


score1 = Score(20)
score2 = Score(10)
score3 = Score(20)

print(score1, score2)
print(score1 == score2)
print(score1 == score3)
