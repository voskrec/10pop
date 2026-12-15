def sum_num(file):
    try:
        with open(file,"r",encoding="utf-8") as data:
            num=[]
            for line in data:
                n=int(line.strip())
                num.append(n)
            if len(num) != 0:
                print(sum(num))
                print(sum(num)/len(num))
                print(max(num))
            else:
                print('чисел нет')
    except FileNotFoundError:
        print('такого файла нет')
    except ValueError:
        print('в файле нету чисел')
sum_num("numbers.txt")    