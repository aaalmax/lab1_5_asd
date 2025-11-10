class Student:
    def __init__(self, last_name: str, course: int, faculty: str, missed_hours: int):
        self.last_name = last_name
        self.course = course
        self.faculty = faculty
        self.missed_hours = missed_hours

    def __str__(self):
        return f"Студент(Прізвище: {self.last_name}, Факультет: {self.faculty}, Курс: {self.course}, Пропущено: {self.missed_hours} год.)"


