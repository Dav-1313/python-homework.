import tkinter as tk


#Берем значение из поля ввода, переводим в Фаренгейты и показываем результат
def convert():
    try:
        celsius = float(entry.get())
        fahrenheit = celsius * 9 / 5 + 32
        result_label.config(text=f"{celsius} °C = {round(fahrenheit, 2)} °F")
    except ValueError:
        result_label.config(text="Ошибка: введите число")


#Создаем главное окно
root = tk.Tk()
root.title("Конвертер температур")
root.geometry("320x180")

#Подсказка для пользователя
label = tk.Label(root, text="Введите температуру в градусах Цельсия:", font=("Arial", 11))
label.pack(pady=10)

#Поле для ввода температуры
entry = tk.Entry(root, font=("Arial", 12), width=10)
entry.pack()

#Кнопка, которая запускает конвертацию
button = tk.Button(root, text="Конвертировать", font=("Arial", 11), command=convert)
button.pack(pady=10)

#Метка, в которой появится результат
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

#Запускаем главный цикл приложения
root.mainloop()
