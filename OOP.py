from abc import ABC, abstractmethod
import math


# ========================================
# 1. Инкапсуляция
# ========================================
class Person:
    """Класс демонстрирует инкапсуляцию"""

    def __init__(self):
        self._age = 0  # Приватный атрибут

    def set_age(self, age):
        """Устанавливает возраст с проверкой"""
        if age < 0:
            print("Ошибка: Возраст не может быть отрицательным!")
        else:
            self._age = age
            print(f"Возраст успешно установлен: {age}")

    def get_age(self):
        """Возвращает возраст"""
        return self._age


# ========================================
# 2. Наследование
# ========================================
class Animal:
    """Базовый класс"""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"


class Dog(Animal):
    """Класс-наследник"""

    def speak(self):
        return "Woof"


class Cat(Animal):
    """Класс-наследник"""

    def speak(self):
        return "Meow"


# ========================================
# 3. Полиморфизм
# ========================================
class Vehicle:
    """Базовый класс транспорта"""

    def move(self):
        return "Vehicle is moving"


class Car(Vehicle):
    """Дочерний класс"""

    def move(self):
        return "Car is driving"


class Bicycle(Vehicle):
    """Дочерний класс"""

    def move(self):
        return "Bicycle is pedaling"


def move(vehicle):
    """Функция демонстрирует полиморфизм"""
    return vehicle.move()


# ========================================
# 4. Абстракция
# ========================================
class Shape(ABC):
    """Абстрактный класс"""

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    """Прямоугольник"""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    """Круг"""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# ========================================
# Тестирование всех частей
# ========================================
if __name__ == "__main__":
    print("=== Контрольная работа по ООП ===\n")

    # 1. Инкапсуляция
    print("1. Инкапсуляция:")
    p = Person()
    p.set_age(25)
    print(f"Текущий возраст: {p.get_age()}")
    p.set_age(-5)
    print("-" * 40)

    # 2. Наследование
    print("2. Наследование:")
    dog = Dog("Buddy")
    cat = Cat("Kitty")
    print(dog.name, dog.speak())
    print(cat.name, cat.speak())
    print("-" * 40)

    # 3. Полиморфизм
    print("3. Полиморфизм:")
    car = Car()
    bike = Bicycle()
    print(move(car))
    print(move(bike))
    print("-" * 40)

    # 4. Абстракция
    print("4. Абстракция:")
    rect = Rectangle(10, 5)
    circle = Circle(7)
    print(f"Площадь прямоугольника: {rect.area()}")
    print(f"Площадь круга: {circle.area():.2f}")