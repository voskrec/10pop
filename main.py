def filter(file):
    try:
        with open(file, "r", encoding="utf-8") as data:
            for line in data:
                if "ERROR" in line:
                    print(line.strip())
    except FileNotFoundError:
        print("Ошибка: файл не найден!")
    except Exception as e:
        print(f"Произошла ошибка: {e}")