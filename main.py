def analyze_logs(input_file, report_file):
    try:
        # Словарь для подсчёта уровней логирования
        stats = {"ERROR": 0, "WARNING": 0, "INFO": 0}

        with open(input_file, "r", encoding="utf-8") as file:
            for line in file:
                for level in stats:
                    if level in line:
                        stats[level] += 1

        # Вывод в консоль
        print("Статистика логов:")
        for level, count in stats.items():
            print(f"{level}: {count}")

        # Сохранение в report.txt
        with open(report_file, "w", encoding="utf-8") as rep:
            rep.write("Статистика логов:\n")
            for level, count in stats.items():
                rep.write(f"{level}: {count}\n")

        print(f"Отчёт сохранён в {report_file}")

    except FileNotFoundError:
        print("Исходный лог-файл не найден")
    except Exception as e:
        print(f"Ошибка: {e}")


# Запуск
analyze_logs("log.txt", "report.txt")