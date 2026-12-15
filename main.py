import random


def create_numbers_file():
    # Создаём файл с 10 случайными числами (по одному на строку)
    with open("numbers.txt", "w", encoding="utf-8") as file:
        for _ in range(10):
            file.write(str(random.randint(1, 100)) + "\n")


def process_numbers():
    try:
        with open("numbers.txt", "r", encoding="utf-8") as file:
            nums = []
            for line in file:
                n = int(line.strip())
                nums.append(n)

        if len(nums) != 0:
            total = sum(nums)
            average = total / len(nums)

            with open("result.txt", "w", encoding="utf-8") as res_file:
                res_file.write(f"Сумма: {total}\n")
                res_file.write(f"Среднее арифметическое: {average}\n")

            print("Результат успешно записан в result.txt")
            print(f"Сумма: {total}, Среднее: {average}")
        else:
            print("Файл с числами пуст")

    except FileNotFoundError:
        print("Файл numbers.txt не найден")
    except ValueError:
        print("В файле есть нечисловые данные")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


# Запуск
create_numbers_file()
process_numbers()