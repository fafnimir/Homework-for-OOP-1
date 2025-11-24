def average_grade(data):
    """Функция для подсчёта среднего балла"""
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
                    lecturer.average_grade = average_grade(lecturer)
                else:
                    lecturer.grades[course] = [grade]
                    lecturer.average_grade = average_grade(lecturer)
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
        self.average_grade = average_grade(self)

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
                    student.average_grade = average_grade(student)
                else:
                    student.grades[course] = [grade]
                    student.average_grade = average_grade(student)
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
            f"У лектора {ind_1.name} {ind_1.surname} "
            f"средний балл выше чем у лектора {ind_2.name} {ind_2.surname}"
            )
    elif ind_1.average_grade > ind_2.average_grade and\
    isinstance(ind_1, Student) and isinstance(ind_2, Student):
        return (
            f"У студента {ind_1.name} {ind_1.surname} "
            f"средний балл выше чем у студента {ind_2.name} {ind_2.surname}"
            )
    elif ind_1.average_grade < ind_2.average_grade and\
    isinstance(ind_1, Lecturer) and isinstance(ind_2, Lecturer):
        return (
            f"У лектора {ind_2.name} {ind_2.surname} "
            f"средний балл выше чем у лектора {ind_1.name} {ind_1.surname}"
            )
    elif ind_1.average_grade < ind_2.average_grade and\
    isinstance(ind_1, Student) and isinstance(ind_2, Student):
        return (
            f"У студента {ind_2.name} {ind_2.surname} "
            f"средний балл выше чем у студента {ind_1.name} {ind_1.surname}"
            )
    elif ind_1.average_grade == ind_2.average_grade and\
    isinstance(ind_1, Lecturer) and isinstance(ind_2, Lecturer):
        return (
            f"У лектора {ind_1.name} {ind_1.surname} "
            f"средний балл такой же, как у лектора {ind_2.name} {ind_2.surname}"
            )
    elif ind_1.average_grade == ind_2.average_grade and\
    isinstance(ind_1, Student) and isinstance(ind_2, Student):
        return (
            f"У студента {ind_1.name} {ind_1.surname} "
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

reviewer_1.courses_attached += ['Python', 'GIT']
reviewer_2.courses_attached += ['Python', 'C++']
lecturer_1.courses_attached += ['Python', 'GIT']
lecturer_2.courses_attached += ['Python', 'GIT']
student_1.courses_in_progress += ['Python', 'GIT']
student_1.finished_courses += ['C++']
student_2.courses_in_progress += ['Python', 'GIT', 'C++']

reviewer_1.rate_hw(student_1, 'Python', 7)
reviewer_1.rate_hw(student_2, 'GIT', 8)
reviewer_2.rate_hw(student_1, 'Python', 6)
reviewer_2.rate_hw(student_2, 'GIT', 10)

student_1.rate_lecture(lecturer_1, 'Python', 8)
student_1.rate_lecture(lecturer_2, 'GIT', 10)
student_2.rate_lecture(lecturer_1, 'GIT', 9)
student_2.rate_lecture(lecturer_2, 'Python', 10)


def students_average_grade_for_course(students_list, course):
    """
    Функция для подсчёта среднего балла за ДЗ по определённому курсу
    среди списка студентов
    """
    total_sum = 0
    total_count = 0
    for student in students_list:
        if course in student.grades:
            grades = student.grades[course]
            total_sum += sum(grades)
            total_count += len(grades)
    if total_count == 0:
        return "Нет оценок"
    
    return (
        f"У студентов на курсе {course} средняя оценка за домашие задания: "
        f"{round(total_sum / total_count, 2)}"
        )


def lecturers_average_grade_for_course(lecturers_list, course):
    """
    Функция для подсчёта среднего балла за лекции по определённому курсу
    среди списка лекторов
    """
    total_sum = 0
    total_count = 0

    for lecturer in lecturers_list:
        if course in lecturer.grades:
            grades = lecturer.grades[course]
            total_sum += sum(grades)
            total_count += len(grades)
    
    if total_count == 0:
        return "Нет оценок"
    
    return (
        f"У лекторов на курсе {course} средняя оценка за лекции: "
        f"{round(total_sum / total_count, 2)}"
        )


# Проверки

print(comparison(student_1, student_2))
print('-----')
print(comparison(lecturer_1, lecturer_2))
print('-----')
print(comparison(student_1, lecturer_2))
print('-----')

print(reviewer_1)
print('-----')
print(reviewer_2)
print('-----')
print(student_1)
print('-----')
print(student_2)
print('-----')
print(lecturer_1)
print('-----')
print(lecturer_2)
print('-----')

students_list = [student_1, student_2]
lecturers_list = [lecturer_1, lecturer_2]

print(students_average_grade_for_course(students_list, 'GIT'))
print('-----')
print(students_average_grade_for_course(students_list, 'Python'))
print('-----')
print(lecturers_average_grade_for_course(lecturers_list, 'Python'))
print('-----')
print(lecturers_average_grade_for_course(lecturers_list, 'GIT'))
print('-----')

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')

print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []
print('-----')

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