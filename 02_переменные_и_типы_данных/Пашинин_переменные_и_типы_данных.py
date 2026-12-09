# Пашинин Давид Денисович
# Задание: простые переменные и типы данных

# Запрашиваем у пользователя имя и фамилию и здороваемся с ним
full_name = input("Введите ваше имя и фамилию через пробел: ")
first_name, last_name = full_name.split()
print("Здравствуйте,", first_name, last_name + "!")
print("Тип переменной full_name:", type(full_name))

# Запрашиваем количество дней (ввод - строка, поэтому переводим в int)
days = int(input("Введите количество дней, чтобы перевести их в часы, минуты и секунды: "))
print("Тип переменной days после int():", type(days))

# Переводим дни в часы, минуты и секунды
hours = days * 24
minutes = hours * 60
seconds = minutes * 60
print(f"{days} дн. = {hours} ч. = {minutes} мин. = {seconds} сек.")

# Запрашиваем строку из стихотворения и считаем её длину
poem_line = input("Введите строку из любимого стихотворения: ")
line_length = len(poem_line)
print(f"В строке {line_length} символов (с учётом пробелов)")

# Запрашиваем индексы и выводим часть строки с помощью среза
start_index = int(input(f"С какого индекса начать вывод (от 0 до {line_length - 1})? "))
end_index = int(input(f"На каком индексе закончить вывод (до {line_length})? "))
print("Часть строки:", poem_line[start_index:end_index])
