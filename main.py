def filter_logs(input_file, output_file):
    try:#пробуем запустить код
#один файлл читаем другой перезаписываем
        with open(input_file, "r", encoding="utf-8") as src, \
             open(output_file, "w", encoding="utf-8") as dst:
            count = 0
            for line in src:
                if "ERROR" in line:
                    dst.write(line)
                    count += 1
        print(f"Готово! Найдено строк с ERROR: {count}. Записаны в {output_file}")
#ловим ошибки
    except FileNotFoundError:
        print("Исходный лог-файл не найден")
    except Exception as e:
        print(f"Ошибка: {e}")
# Запуск
filter_logs("log.txt", "errors.txt")
