from course import Course

course = Course("Git негіздері", 2)
print("Курс:", course.title, "| орын саны:", course.seats)
print("1-студентті тіркеу:", course.enroll("Студент 1"))
print("Қайта тіркеу:", course.enroll("Студент 1"))
print("2-студентті тіркеу:", course.enroll("Студент 2"))
print("3-студентті тіркеу (орын жоқ):", course.enroll("Студент 3"))
print("1-студенттің бас тартуы:", course.cancel("Студент 1"))
print("Қайта бас тарту:", course.cancel("Студент 1"))
print("3-студентті тіркеу:", course.enroll("Студент 3"))
print("Тіркелгендер:", ", ".join(course.students))