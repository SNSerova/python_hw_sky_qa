# 3) Вложенные классы (тренировка)

from student import Student
from course_group import CourseGroup

# создаём основного студента
main_student = Student("Анна", "Иванова", 20, 2)

# создаём сокурсников
classmates = [
    Student("Пётр", "Петров", 21, 2),
    Student("Мария", "Сидорова", 19, 2),
]

# создаём группу, передавая туда объекты
group = CourseGroup(main_student, classmates)

# печатаем информацию
friends = ", ".join(f"{s.name} {s.surname}" for s in group.classmates)
print(f"{group.student.name} {group.student.surname}, "
      f"{group.student.age} лет, учится на курсе {group.student.course} вместе с: {friends}")
