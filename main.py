# 1. Загружаем задачи из файла (если файла ещё нет — список пустой)
try:
    with open("tasks.txt", "r", encoding="utf-8") as file:
        tasks = [line.strip() for line in file]
except FileNotFoundError:
    tasks = []


# 2. Главный цикл программы
while True:
    print("\n1 - Показать задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить выполненной")
    print("0 - Выход")

    choice = input("Выбери пункт: ")

    if choice == "1":
        for i in range(len(tasks)):
            print(i + 1, tasks[i])

    elif choice == "2":
        text = input("Введите задачу: ")
        tasks.append("[ ] " + text)

    elif choice == "3":
        for i in range(len(tasks)):
            print(i + 1, tasks[i])
        num = int(input("Номер выполненной задачи: "))
        # заменяем "[ ]" на "[X]" только один раз в начале строки
        tasks[num - 1] = tasks[num - 1].replace("[ ]", "[X]", 1)

    elif choice == "0":
        # Сохраняем все задачи обратно в файл
        with open("tasks.txt", "w", encoding="utf-8") as file:
            for task in tasks:
                file.write(task + "\n")
        print("Задачи сохранены. Выход.")
        break

    else:
        print("Нет такого пункта!")