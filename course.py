class Course:
    def __init__(self, title, seats):
        self.title = title
        self.seats = seats
        self.students = []

    def enroll(self, student):
        if len(self.students) >= self.seats:
            return False
        self.students.append(student)
        return True