def get_quiz_score():
    return float(input("Quiz score: "))


def get_exam_score():
    return float(input("Exam score: "))


def compute_weighted_score(quiz, exam):
    return (quiz * 0.4) + (exam * 0.6)


def check_pass(score):
    if score >= 60:
        return "Pass!"
    return "Fail!"


quiz_score = get_quiz_score()
exam_score = get_exam_score()
weighted_score = compute_weighted_score(quiz_score, exam_score)
print("Status:", check_pass(weighted_score))
