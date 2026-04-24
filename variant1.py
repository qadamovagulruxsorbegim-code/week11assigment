class ExamError(Exception):
    pass


class StudentAlreadyRegisteredError(ExamError):
    def __init__(self, name):
        error_text = f"student already registered: {name}"
        self.name = name
        super().__init__(error_text)


class StudentNotRegisteredError(ExamError):
    def __init__(self, name):
        error_text = f"student not registered: {name}"
        self.name = name
        super().__init__(error_text)


class InvalidAnswerError(ExamError):
    def __init__(self, question_num, valid_options):
        error_text = f"invalid answer for question {question_num}. valid options: {valid_options}"
        self.question_num = question_num
        self.valid_options = valid_options
        super().__init__(error_text)


class ExamGrader:
    def __init__(self, answer_key):
        self.answer_key = answer_key
        self.students = {}

    def register_student(self, name):
        if name in self.students:
            raise StudentAlreadyRegisteredError(name)
        self.students[name] = {}

    def submit_answer(self, name, question_num, answer):
        try:
            student_answers = self.students[name]
        except KeyError:
            raise StudentNotRegisteredError(name) from None

        if question_num not in self.answer_key:
            raise InvalidAnswerError(question_num, list(self.answer_key.keys()))

        student_answers[question_num] = answer

    def grade(self, name):
        try:
            answers = self.students[name]
        except KeyError:
            raise StudentNotRegisteredError(name) from None

        if not answers:
            return 0

        correct = 0
        total = len(self.answer_key)

        for q, right_ans in self.answer_key.items():
            if q in answers and answers[q] == right_ans:
                correct += 1

        return int((correct / total) * 100)


# ---- test run ----
key = {1: "B", 2: "A", 3: "C", 4: "D"}
grader = ExamGrader(key)

grader.register_student("Dana")
grader.register_student("Emir")

grader.submit_answer("Dana", 1, "B")
grader.submit_answer("Dana", 2, "A")
grader.submit_answer("Dana", 3, "B")
grader.submit_answer("Dana", 4, "D")

grader.submit_answer("Emir", 1, "B")
grader.submit_answer("Emir", 2, "C")

print(f"Dana: {grader.grade('Dana')}%")
print(f"Emir: {grader.grade('Emir')}%")

tests = [
    lambda: grader.register_student("Dana"),
    lambda: grader.submit_answer("Zara", 1, "A"),
    lambda: grader.submit_answer("Emir", 7, "A"),
]

for test in tests:
    try:
        test()
    except ExamError as e:
        print(e)