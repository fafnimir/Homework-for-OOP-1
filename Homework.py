def average_grade(data):
    """Функция для подсчёта среднего"""
    sum_ = 0
    len_ = 0
    for value in data.grades.values():
        sum_ += sum(value)
        len_ += len(value)
    if data.grades == {}:
        return 0
    else:
        return round(sum_/len_, 2)


class Student:
    
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.average_grade = average_grade(self)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress\
        and course in lecturer.courses_attached:
            if grade > 0 and grade <= 10:
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    lecturer.grades[course] = [grade]
            else:
                return 'Ошибка'
        else:
            return 'Ошибка'

    def __str__(self):
        return (
            f"Имя: {self.name}\nФамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.average_grade}\n"
            f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
            f"Завершённые курсы: {', '.join(self.finished_courses)}"
            )


class Mentor:
    
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        return (
            f"Имя: {self.name}\nФамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {self.average_grade}"
            )


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
    
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached\
        and course in student.courses_in_progress:
            if grade > 0 and grade <= 10:
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                return 'Ошибка'
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def comparison(ind_1, ind_2):
    """Функция для сравнения среднего балла для двух студентов или двух лекторов"""
    if ind_1.average_grade > ind_2.average_grade and\
    isinstance(ind_1, Lecturer) and isinstance(ind_2, Lecturer):
        return (
            f"У лектора {ind_1.name} {ind_1.surname}"
            f"средний балл выше чем у лектора {ind_2.name} {ind_2.surname}"
            )
    elif ind_1.average_grade > ind_2.average_grade and\
    isinstance(ind_1, Student) and isinstance(ind_2, Student):
        return (
            f"У студента {ind_1.name} {ind_1.surname}"
            f"средний балл выше чем у студента {ind_2.name} {ind_2.surname}"
            )
    elif ind_1.average_grade < ind_2.average_grade and\
    isinstance(ind_1, Lecturer) and isinstance(ind_2, Lecturer):
        return (
            f"У лектора {ind_2.name} {ind_2.surname}"
            f"средний балл выше чем у лектора {ind_1.name} {ind_1.surname}"
            )
    elif ind_1.average_grade < ind_2.average_grade and\
    isinstance(ind_1, Student) and isinstance(ind_2, Student):
        return (
            f"У студента {ind_2.name} {ind_2.surname}"
            f"средний балл выше чем у студента {ind_1.name} {ind_1.surname}"
            )
    elif ind_1.average_grade == ind_2.average_grade and\
    isinstance(ind_1, Lecturer) and isinstance(ind_2, Lecturer):
        return (
            f"У лектора {ind_1.name} {ind_1.surname}"
            f"средний балл такой же, как у лектора {ind_2.name} {ind_2.surname}"
            )
    elif ind_1.average_grade == ind_2.average_grade and\
    isinstance(ind_1, Student) and isinstance(ind_2, Student):
        return (
            f"У студента {ind_1.name} {ind_1.surname}"
            f"средний балл такой же, как у студента {ind_2.name} {ind_2.surname}"
            )
    else:
        return 'Ошибка, возможно вы пытаетесь сравнить студента и лектора'


reviewer_1 = Reviewer('Иван', 'Охлобыстин')
reviewer_2 = Reviewer('Сергей', 'Иванов')
lecturer_1 = Lecturer('Пётр', 'Севастьянов')
lecturer_2 = Lecturer('Валентин', 'Петров')
student_1 = Student('Василиса', 'Верёвкина', 'Ж')
student_2 = Student('Олег', 'Алексеев', 'М')


# Проверка 1

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')

print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []


# проверка 2

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')
 
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']
 
print(student.rate_lecture(lecturer, 'Python', 7))   # None
print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка
 
print(lecturer.grades)  # {'Python': [7]}  