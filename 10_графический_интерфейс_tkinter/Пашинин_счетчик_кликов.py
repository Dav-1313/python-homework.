import tkinter as tk

#Переменная для хранения количества нажатий
count = 0


#При каждом нажатии увеличиваем счетчик на 1 и обновляем текст метки
def on_button_click():
    global count
    count = count + 1
    label.config(text=f"Количество нажатий: {count}")


#Создаем главное окно
root = tk.Tk()
root.title("Счетчик кликов")
root.geometry("300x150")

#Метка, которая показывает количество нажатий
label = tk.Label(root, text="Количество нажатий: 0", font=("Arial", 14))
label.pack(pady=20)

#Кнопка, при нажатии на которую срабатывает функция on_button_click
button = tk.Button(root, text="Нажми меня", font=("Arial", 12), command=on_button_click)
button.pack()

#Запускаем главный цикл приложения
root.mainloop()
