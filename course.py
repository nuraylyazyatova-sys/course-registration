class Course:
    def __init__(self, title, seats):
        self.title = title
        self.seats = seats
        self.students = []

    def enroll(self, student):
        if student in self.students:
            return False
        if len(self.students) >= self.seats:
            return False
        self.students.append(student)
        return True

    def cancel(self, student):
        if student not in self.students:
            return False
        self.students.remove(student)
        return True