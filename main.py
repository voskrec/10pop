import csv


def average_student_grades(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            grades = {}  # ФИО -> список оценок

            for row in reader:
                name = row["ФИО"]
                grade = int(row["Оценка"])
                if name not in grades:
                    grades[name] = []
                grades[name].append(grade)

            if len(grades) != 0:
                print("Средний балл студентов:")
                for name, marks in grades.items():
                    avg = sum(marks) / len(marks)
                    print(f"{name}: {avg:.2f}")
            else:
                print("В файле нет данных")

    except FileNotFoundError:
        print("Файл не найден")
    except ValueError:
        print("Оценка не является числом")
    except KeyError:
        print("В CSV нет нужных столбцов (ФИО, Предмет, Оценка)")


# Запуск
average_student_grades("students.csv")