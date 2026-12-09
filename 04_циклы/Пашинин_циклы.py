#Задание 1
#Запрашиваем у пользователя число от 1 до 12 и выводим таблицу умножения
number = int(input("Введите число от 1 до 12: "))

if 1 <= number <= 12:
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")
else:
    print("Число должно быть от 1 до 12")


#Задание 2
#Спрашиваем у пользователя, в каком направлении вести отсчет
direction = input("В каком направлении вести отсчет? (прямой/обратный): ")

if direction == "прямой":
    #Прямой отсчет от 1 до введенного числа
    end = int(input("Введите число: "))
    for i in range(1, end + 1):
        print(i)
elif direction == "обратный":
    #Обратный отсчет от 20 до введенного числа
    end = int(input("Введите число меньше 20: "))
    for i in range(20, end - 1, -1):
        print(i)
else:
    print("I don't understand")


#Задание 3
#Запрашиваем число, пока пользователь не введет число больше 5
num = int(input("Введите число: "))

while num <= 5:
    num = int(input("Введите число еще раз: "))

print(f"The last number you entered was a {num}")
