import csv

#Задание 1
#Создаем файл Numbers.txt и записываем в него пять чисел через запятую
file = open("Numbers.txt", "w")
file.write("5,12,7,30,18")
file.close()
print("Файл Numbers.txt создан")


#Задание 2
#Создаем файл Books.csv с тремя столбцами: книга, автор, год выпуска
#Кодировка utf-8-sig нужна, чтобы Excel правильно показывал русские буквы
file = open("Books.csv", "w", newline="", encoding="utf-8-sig")
writer = csv.writer(file)
writer.writerow(["Книга", "Автор", "Год выпуска"])
writer.writerow(["Мастер и Маргарита", "Михаил Булгаков", 1967])
writer.writerow(["Война и мир", "Лев Толстой", 1869])
writer.writerow(["Преступление и наказание", "Федор Достоевский", 1866])
writer.writerow(["Евгений Онегин", "Александр Пушкин", 1833])
writer.writerow(["Вишневый сад", "Антон Чехов", 1904])
file.close()
print("Файл Books.csv создан")


#Задание 3
#Запрашиваем у пользователя новую книгу
title = input("Введите название книги: ")
author = input("Введите автора: ")
year = input("Введите год выпуска: ")

#Открываем файл в режиме a и добавляем запись в конец
file = open("Books.csv", "a", newline="", encoding="utf-8-sig")
writer = csv.writer(file)
writer.writerow([title, author, year])
file.close()

#Открываем файл для чтения и выводим каждую строку отдельно
file = open("Books.csv", "r", encoding="utf-8-sig")
reader = csv.reader(file)
for row in reader:
    print(row[0], "-", row[1], "-", row[2])
file.close()
