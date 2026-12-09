import datetime
import math


#Задание 1
#Класс Book с названием, автором и годом издания
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    #Считаем, сколько лет прошло с публикации книги
    def get_age(self):
        current_year = datetime.date.today().year
        return current_year - self.year


#Создаем несколько книг и выводим информацию о них
book1 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967)
book2 = Book("Преступление и наказание", "Федор Достоевский", 1866)
book3 = Book("Мы", "Евгений Замятин", 1920)

for book in [book1, book2, book3]:
    print(f"«{book.title}», {book.author}, {book.year} год. Книге {book.get_age()} лет")


#Задание 2
#Класс Restaurant с названием и типом кухни
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    #Выводим оба атрибута
    def describe_restaurant(self):
        print("Название ресторана:", self.restaurant_name)
        print("Кухня:", self.cuisine_type)

    #Сообщаем, что ресторан открыт
    def open_restaurant(self):
        print(f"Ресторан «{self.restaurant_name}» открыт!")


restaurant = Restaurant("Тануки", "японская")
restaurant.describe_restaurant()
restaurant.open_restaurant()


#Задание 3*
#Базовый класс Shape с методом area()
class Shape:
    def area(self):
        return 0


#Прямоугольник наследуется от Shape
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


#Круг наследуется от Shape
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


#Создаем несколько фигур и выводим их площади
rect1 = Rectangle(3, 4)
rect2 = Rectangle(5, 10)
circle1 = Circle(2)
circle2 = Circle(7)

print("Площадь прямоугольника 3 на 4:", rect1.area())
print("Площадь прямоугольника 5 на 10:", rect2.area())
print("Площадь круга с радиусом 2:", round(circle1.area(), 2))
print("Площадь круга с радиусом 7:", round(circle2.area(), 2))
