import csv

def analyze_sales(file):
    try:
        with open(file, "r", encoding="utf-8") as data:
            reader = csv.DictReader(data)
            
            total_revenue = 0          # общая выручка
            sales_count = {}           # словарь: товар -> количество штук

            for row in reader:
                product = row["товар"]
                price = float(row["цена"])
                qty = int(row["количество"])

                total_revenue += price * qty
                sales_count[product] = sales_count.get(product, 0) + qty

            if len(sales_count) != 0:
                # товар с максимальным количеством проданных штук
                best_product = max(sales_count, key=sales_count.get)

                print(f"Общая выручка: {total_revenue}")
                print(f"Самый продаваемый товар: {best_product} ({sales_count[best_product]} шт.)")
            else:
                print("В файле нет данных о продажах")

    except FileNotFoundError:
        print("Такого файла нет")
    except ValueError:
        print("Ошибка в данных: цена или количество не являются числом")
    except KeyError:
        print("В файле нет нужных столбцов (товар, цена, количество)")


# Вызов функции
analyze_sales("sales.csv")