import sqlite3

#Задание 1. Создаем и наполняем базу данных
#Подключаемся к базе данных (если файла books.db нет, он будет создан)
con = sqlite3.connect("books.db")
cur = con.cursor()

#Включаем проверку связей между таблицами, без этого SQLite не следит за внешними ключами
cur.execute("PRAGMA foreign_keys = ON;")

#Таблица авторов. Имя и фамилия обязательны, остальные поля могут быть пустыми
#(например, у современных авторов нет года смерти)
query_1 = """
    CREATE TABLE IF NOT EXISTS `Authors`(
        `id` BIGINT PRIMARY KEY,
        `First_Name` VARCHAR(50) NOT NULL,
        `Last_Name` VARCHAR(50) NOT NULL,
        `Birth_Year` INT NULL,
        `Death_Year` INT NULL,
        `Bio` TEXT NULL
    );
"""

#Таблица книг. Author_id связан с полем id таблицы Authors
query_2 = """
    CREATE TABLE IF NOT EXISTS `Books`(
        `id` BIGINT PRIMARY KEY,
        `Title` VARCHAR(255) NOT NULL,
        `Published_date` INT NULL,
        `Author_id` BIGINT NOT NULL,
        FOREIGN KEY (Author_id) REFERENCES Authors(id)
    );
"""

cur.execute(query_1)
cur.execute(query_2)

#Данные для заполнения: 6 авторов и 15 книг
authors = [
    (1, "Александр", "Пушкин", 1799, 1837, "Русский поэт, драматург и прозаик"),
    (2, "Лев", "Толстой", 1828, 1910, "Писатель, автор романов-эпопей"),
    (3, "Федор", "Достоевский", 1821, 1881, "Писатель, мастер психологического романа"),
    (4, "Михаил", "Булгаков", 1891, 1940, "Писатель, драматург и врач по образованию"),
    (5, "Антон", "Чехов", 1860, 1904, "Писатель, драматург, автор коротких рассказов"),
    (6, "Виктор", "Пелевин", 1962, None, "Современный писатель-постмодернист"),
]

books = [
    (1, "Евгений Онегин", 1833, 1),
    (2, "Капитанская дочка", 1836, 1),
    (3, "Война и мир", 1869, 2),
    (4, "Анна Каренина", 1878, 2),
    (5, "Преступление и наказание", 1866, 3),
    (6, "Идиот", 1869, 3),
    (7, "Братья Карамазовы", 1880, 3),
    (8, "Мастер и Маргарита", 1967, 4),
    (9, "Собачье сердце", 1987, 4),
    (10, "Вишневый сад", 1904, 5),
    (11, "Палата №6", 1892, 5),
    (12, "Чапаев и Пустота", 1996, 6),
    (13, "Generation «П»", 1999, 6),
    (14, "Пиковая дама", 1834, 1),
    (15, "Бесы", 1872, 3),
]

#INSERT OR IGNORE - чтобы при повторном запуске не было ошибки, что такие id уже есть
cur.executemany("INSERT OR IGNORE INTO Authors VALUES(?, ?, ?, ?, ?, ?);", authors)
cur.executemany("INSERT OR IGNORE INTO Books VALUES(?, ?, ?, ?);", books)
con.commit()


#Задание 2. Выводим данные на экран
#Выводим все книги из таблицы Books
def show_books():
    results = cur.execute("SELECT * FROM Books;")
    for result in results:
        print(result)


#Выводим всех авторов из таблицы Authors
def show_authors():
    results = cur.execute("SELECT * FROM Authors;")
    for result in results:
        print(result)


#Задание 3. Добавляем данные
#Запрашиваем данные о книге и добавляем ее в базу
def add_book():
    book_id = int(input("Введите id книги: "))
    title = input("Введите название книги: ")
    published_date = int(input("Введите год публикации: "))
    author_id = int(input("Введите id автора: "))

    #Если автора с таким id нет, база выдаст ошибку, и мы сообщим о ней пользователю
    try:
        cur.execute("INSERT INTO Books VALUES(?, ?, ?, ?);",
                    (book_id, title, published_date, author_id))
        con.commit()
        print("Книга добавлена")
    except sqlite3.IntegrityError:
        print("Ошибка: книга с таким id уже есть или автора с таким id нет в базе")


#Запрашиваем данные об авторе и добавляем его в базу
def add_author():
    author_id = int(input("Введите id автора: "))
    first_name = input("Введите имя автора: ")
    last_name = input("Введите фамилию автора: ")
    birth_year = int(input("Введите год рождения: "))

    #Год смерти и биографию можно оставить пустыми, тогда в базу запишется NULL
    death_year = input("Введите год смерти (если автор жив, нажмите Enter): ")
    if death_year == "":
        death_year = None
    else:
        death_year = int(death_year)

    bio = input("Введите краткую биографию (можно пропустить, нажав Enter): ")
    if bio == "":
        bio = None

    try:
        cur.execute("INSERT INTO Authors VALUES(?, ?, ?, ?, ?, ?);",
                    (author_id, first_name, last_name, birth_year, death_year, bio))
        con.commit()
        print("Автор добавлен")
    except sqlite3.IntegrityError:
        print("Ошибка: автор с таким id уже есть в базе")


#Задание 4. Меню программы
print("Меню программы:")
print("1) Отобразить данные об авторах;")
print("2) Отобразить данные о книгах;")
print("3) Добавить нового автора;")
print("4) Добавить новую книгу;")

choice = input("Введите соответствующее число (1-4): ")

if choice == "1":
    show_authors()
elif choice == "2":
    show_books()
elif choice == "3":
    add_author()
elif choice == "4":
    add_book()
else:
    print("Введено неверное значение")

con.close()
