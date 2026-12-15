def add_note():
    try:
        with open("notes.txt", "a", encoding="utf-8") as file:
            while True:
                text = input("Введите строку (или 'выход' для завершения): ")
                if text.lower() == "выход":
                    break
                file.write(text + "\n")
        print("Записи сохранены в notes.txt")
    except Exception as e:
        print(f"Ошибка при записи: {e}")


def read_notes():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            print("\n--- Все записи из notes.txt ---")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("Файл notes.txt ещё не создан!")


# Запуск
add_note()
read_notes()