#Задание 1
#Запрашиваем у пользователя два числа
first = int(input("Введите первое число: "))
second = int(input("Введите второе число: "))

#Если первое больше второго, выводим сначала второе, потом первое
if first > second:
    print(second, first)
else:
    print(first, second)


#Задание 2
#Запрашиваем у пользователя любимый цвет
colour = input("Какой ваш любимый цвет? ")

#Проверяем, ввел ли пользователь red
if colour == "red" or colour == "RED" or colour == "Red":
    print("I like red too")
else:
    print(f"I don't like {colour}, I prefer red")
