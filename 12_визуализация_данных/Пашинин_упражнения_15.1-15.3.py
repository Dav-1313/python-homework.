import matplotlib.pyplot as plt
from random import choice


#Упражнение 15.1. Кубы
#Сначала наносим на диаграмму первые пять кубов
x_values = [1, 2, 3, 4, 5]
y_values = [1, 8, 27, 64, 125]

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, s=100)

#Заголовок диаграммы и подписи осей
ax.set_title("Кубы чисел от 1 до 5", fontsize=20)
ax.set_xlabel("Число", fontsize=14)
ax.set_ylabel("Куб числа", fontsize=14)
ax.tick_params(axis='both', labelsize=12)

plt.show()

#Теперь первые 5000 кубов, значения считаем в цикле
x_values = list(range(1, 5001))
y_values = [x**3 for x in x_values]

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, s=10)

ax.set_title("Кубы чисел от 1 до 5000", fontsize=20)
ax.set_xlabel("Число", fontsize=14)
ax.set_ylabel("Куб числа", fontsize=14)
ax.tick_params(axis='both', labelsize=12)

#Диапазон осей: x от 0 до 5100, y от 0 до 5100 в кубе
ax.axis([0, 5100, 0, 5100**3])

plt.show()


#Упражнение 15.2. Цветные кубы
#Та же диаграмма, но цвет точки зависит от значения y (цветовая карта Reds)
fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Reds, s=10)

ax.set_title("Цветные кубы", fontsize=20)
ax.set_xlabel("Число", fontsize=14)
ax.set_ylabel("Куб числа", fontsize=14)
ax.tick_params(axis='both', labelsize=12)
ax.axis([0, 5100, 0, 5100**3])

plt.show()


#Упражнение 15.3. Молекулярное движение
#Класс для генерирования случайных блужданий (из random_walk.py)
class RandomWalk():

    def __init__(self, num_points=5000):
        self.num_points = num_points

        #Все блуждания начинаются с точки (0, 0)
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        #Шаги генерируются, пока не наберется нужное количество точек
        while len(self.x_values) < self.num_points:

            #Определяем направление и длину шага по x и по y
            x_direction = choice([1, -1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_direction * x_distance

            y_direction = choice([1, -1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_direction * y_distance

            #Пропускаем шаги, при которых точка стоит на месте
            if x_step == 0 and y_step == 0:
                continue

            #Считаем координаты следующей точки
            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step

            self.x_values.append(x)
            self.y_values.append(y)


#Программа rw_visual.py, в которой scatter() заменен на plot()
while True:
    #Строим случайное блуждание из 5000 точек
    rw = RandomWalk(5000)
    rw.fill_walk()

    plt.style.use('classic')
    fig, ax = plt.subplots(figsize=(15, 9))

    #Рисуем путь пыльцевого зерна линией
    ax.plot(rw.x_values, rw.y_values, linewidth=1)

    #Выделяем первую и последнюю точки
    #zorder=3 нужен, чтобы точки рисовались поверх линии, а не под ней
    ax.scatter(0, 0, c='green', edgecolors='none', s=100, zorder=3)
    ax.scatter(rw.x_values[-1], rw.y_values[-1], c='red', edgecolors='none', s=100, zorder=3)

    #Убираем оси
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)

    plt.show()

    keep_running = input("Построить еще одно блуждание? (y/n): ")
    if keep_running == 'n':
        break
