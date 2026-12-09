#Задача 016
#Спрашиваем, идет ли дождь, и переводим ответ в нижний регистр
rain = input("Идет дождь? (yes/no): ").lower()

if rain == "yes":
    #Если идет дождь, спрашиваем про ветер
    wind = input("На улице ветрено? (yes/no): ").lower()
    if wind == "yes":
        print("It is too windy for an umbrella")
    else:
        print("Take an umbrella")
else:
    print("Enjoy your day")


#Задача 017
#Спрашиваем возраст и выводим сообщение в зависимости от него
age = int(input("Сколько вам лет? "))

if age >= 18:
    print("You can vote")
elif age == 17:
    print("You can learn to drive")
elif age == 16:
    print("You can buy a lottery ticket")
else:
    print("You can go Trick-or-Treating")


#Задача 018
#Запрашиваем число и проверяем, в каком оно диапазоне
num = int(input("Введите число: "))

if num < 10:
    print("Too low")
elif num <= 20:
    print("Correct")
else:
    print("Too high")


#Задача 019
#Просим ввести 1, 2 или 3
choice = input("Введите 1, 2 или 3: ")

if choice == "1":
    print("Thank you")
elif choice == "2":
    print("Well done")
elif choice == "3":
    print("Correct")
else:
    print("Error message")


#Задача 041
#Запрашиваем имя и число
name = input("Введите имя: ")
times = int(input("Введите число: "))

#Если число меньше 10, выводим имя столько раз, иначе три раза Too high
if times < 10:
    for i in range(times):
        print(name)
else:
    for i in range(3):
        print("Too high")


#Задача 042
#Заводим переменную total и пять раз запрашиваем число
total = 0

for i in range(5):
    num = int(input("Введите число: "))
    answer = input("Добавить это число к сумме? (да/нет): ")
    if answer == "да":
        total = total + num

print("total =", total)


#Задача 047
#Запрашиваем два числа и складываем их
total = int(input("Введите число: "))
total = total + int(input("Введите еще одно число: "))

#Добавляем числа, пока пользователь отвечает y
again = input("Хотите прибавить еще одно число? (y/n): ")
while again == "y":
    total = total + int(input("Введите число: "))
    again = input("Хотите прибавить еще одно число? (y/n): ")

print("Сумма:", total)


#Задача 048
#Приглашаем гостей на вечеринку, пока пользователь не ответит нет
count = 0
again = "да"

while again == "да":
    guest = input("Кого вы хотите пригласить на вечеринку? ")
    print(f"{guest} has been invited")
    count = count + 1
    again = input("Хотите пригласить кого-то еще? (да/нет): ")

print("Количество приглашенных:", count)
