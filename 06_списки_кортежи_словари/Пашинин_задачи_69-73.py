#Задача 069
#Создаем кортеж с пятью странами и выводим его
countries = ("Россия", "Китай", "Индия", "Бразилия", "Египет")
print(countries)

#Запрашиваем страну и выводим ее индекс
country = input("Введите название одной из этих стран: ")
if country in countries:
    print("Индекс этой страны:", countries.index(country))
else:
    print("Такой страны нет в кортеже")


#Задача 070
#Запрашиваем число и выводим страну, которая стоит на этой позиции
position = int(input("Введите число от 0 до 4: "))
if 0 <= position <= 4:
    print("На этой позиции стоит:", countries[position])
else:
    print("Такой позиции нет")


#Задача 071
#Создаем список с двумя видами спорта
sports = ["футбол", "теннис"]

#Добавляем любимый вид спорта пользователя в конец списка
favourite = input("Какой ваш любимый вид спорта? ")
sports.append(favourite)

#Сортируем список и выводим его
sports.sort()
print(sports)


#Задача 072
#Создаем список с шестью школьными предметами
subjects = ["математика", "русский язык", "история", "физика", "химия", "биология"]
print(subjects)

#Спрашиваем, какие предметы не нравятся, и удаляем их, пока пользователь не нажмет Enter
subject = input("Какой предмет вам не нравится? (Enter - закончить): ")
while subject != "":
    if subject in subjects:
        subjects.remove(subject)
    else:
        print("Такого предмета нет в списке")
    subject = input("Какой еще предмет вам не нравится? (Enter - закончить): ")

print(subjects)


#Задача 073
#Запрашиваем четыре любимых блюда и сохраняем их в словарь с ключами от 1 до 4
dishes = {}
for i in range(1, 5):
    dishes[i] = input(f"Введите любимое блюдо №{i}: ")

#Выводим словарь с индексами и элементами
for key in dishes:
    print(key, "-", dishes[key])

#Спрашиваем, какое блюдо удалить, и удаляем его
number = int(input("Введите номер блюда, которое хотите удалить: "))
if number in dishes:
    del dishes[number]
else:
    print("Такого номера нет")

#Сортируем оставшиеся блюда и снова записываем их в словарь с номерами от 1
rest = sorted(dishes.values())
dishes = {}
for i in range(len(rest)):
    dishes[i + 1] = rest[i]

for key in dishes:
    print(key, "-", dishes[key])
