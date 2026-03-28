groupmates = [
 {
    "name": "Дмитрий",
    "group": "bst2256",
    "age": 19,
    "marks": [4, 3, 5, 5, 4]
 },
 {
    "name": "Маргарита",
    "group": "bst2256",
    "age": 18,
    "marks": [5, 5, 5, 5, 5]
 },
 {
    "name": "Оксана",
    "group": "bst2256",
    "age": 19,
    "marks": [3, 5, 4, 3, 5]
 },
 {
    "name": "Андрей",
    "group": "bst2256",
    "age": 18,
    "marks": [5, 5, 5, 4, 5]
 }
]


def print_students(students):
    print(
        "Имя студента".ljust(15),
        "Группа".ljust(8),
        "Возраст".ljust(8),
        "Оценки".ljust(20)
    )

    for student in students:
        print(
            student["name"].ljust(15),
            student["group"].ljust(8),
            str(student["age"]).ljust(8),
            str(student["marks"]).ljust(20)
        )

    print("\n")


# print_students(groupmates)

def filter_students_by_average(students, min_average):
    # создаю пустой список для подходящих студентов
    result = []
    # прохожу по всем студентам
    for student in students:
        marks = student["marks"]  # беру оценки студента
        # Переменная для подсчета среднего балла
        total = 0
        for mark in marks:
            total += mark  # складываю оценки

        average = total / len(marks)  # деление суммы на количество оценок для получения среднего балла

        # если средний балл больше заданного
        if average > min_average:
            result.append(student)  # добавляем студента в список

    # возвращаем список отфильтрованных студентов
    return result


filtered = filter_students_by_average(groupmates, 4.5)

print_students(filtered)
