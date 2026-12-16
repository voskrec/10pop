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
# Запускdef safe_read(filename):
    #пробуем запустить код
    try:
        with open(filename, "r", encoding="utf-8") as file:
            #прочитанную строку добавляем в список
            lines = []
            for line in file:
                clean_line = line.strip()
                lines.append(clean_line)
        return lines
    #ловим ошибки
    except FileNotFoundError:
        print(f"Извините, файл '{filename}' не найден.")
        return []
    except PermissionError:
        print(f"Извините, нет прав на чтение файла '{filename}'.")
        return []
    except Exception as e:
        print(f"Не удалось прочитать файл: {e}")
        return []
# пробуем
data = safe_read("some_file.txt")
print("Получено строк:", len(data))

filter_logs("log.txt", "errors.txt")
