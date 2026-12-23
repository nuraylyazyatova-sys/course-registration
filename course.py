class Course:
    def __init__(self, title, seats):
        self.title = title
        self.seats = seats
        self.students = []
        
    def enroll(self, student):
        self.students.append(student)
        return True
        