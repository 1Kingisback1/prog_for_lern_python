# -*- coding: utf-8 -*-
"""
РАСШИРЕНИЕ КОНТЕНТА - ЧАСТЬ 2
Дополнение к lessons_comprehensive_ultra.py
"""

# ==============================================================================
# LOOPS SECTION - ЦИКЛЫ (20 KB)
# ==============================================================================

LOOPS_SECTION = {
    'for_loops': {
        'id': 'for_loops_comprehensive',
        'title': 'Циклы FOR - полное руководство',
        'theory': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                       ЦИКЛ FOR                                            ║
╚═══════════════════════════════════════════════════════════════════════════╝

СИНТАКСИС:
for переменная in последовательность:
    код

ПЕРЕБОР СПИСКА:
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num)
# Вывод:
# 1
# 2
# 3
# 4
# 5

ПЕРЕБОР СТРОКИ:
word = "Python"
for letter in word:
    print(letter)
# Вывод: P y t h o n

ПЕРЕБОР ДИАПАЗОНА:
for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):   # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):  # 0, 2, 4, 6, 8 (с шагом 2)
    print(i)

ПЕРЕБОР СО СКОЛЬКАМИ ПЕРЕМЕННЫМИ:
items = [(1, "a"), (2, "b"), (3, "c")]
for num, letter in items:
    print(f"{num}: {letter}")

ВСТРОЕННАЯ ФУНКЦИЯ ENUMERATE:
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
# 0: apple
# 1: banana
# 2: cherry

ВСТРОЕННАЯ ФУНКЦИЯ ZIP:
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name}: {age} лет")

BREAK - ВЫХОД ИЗ ЦИКЛА:
for i in range(10):
    if i == 5:
        break  # Выход из цикла
    print(i)
# Вывод: 0 1 2 3 4

CONTINUE - ПРОПУСТИТЬ ИТЕРАЦИЮ:
for i in range(5):
    if i == 2:
        continue  # Пропустить
    print(i)
# Вывод: 0 1 3 4

ELSE БЛОК (выполняется если цикл завершился нормально):
for i in range(3):
    if i == 10:
        break
    print(i)
else:
    print("Цикл завершился!")
# Вывод: 0 1 2 Цикл завершился!

LIST COMPREHENSION (элегантный способ создать список):
squares = [x**2 for x in range(1, 6)]
# [1, 4, 9, 16, 25]

evens = [x for x in range(1, 11) if x % 2 == 0]
# [2, 4, 6, 8, 10]

ВЛОЖЕННЫЙ ЦИКЛ:
for i in range(3):
    for j in range(2):
        print(f"({i}, {j})", end=" ")
# Вывод: (0, 0) (0, 1) (1, 0) (1, 1) (2, 0) (2, 1)

ТАБЛИЦА УМНОЖЕНИЯ:
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}*{j}={i*j}", end="  ")
    print()  # Новая строка

ЦИКЛ ПО СЛОВАРЮ:
person = {"name": "Alice", "age": 25, "city": "NYC"}
for key, value in person.items():
    print(f"{key}: {value}")

ЦИКЛ ПО ДИАПАЗОНУ ЛИЦ СПИСКА:
for i in range(0, len(numbers), 2):
    print(numbers[i])
''',
        'examples': [
            {
                'title': 'Пример 1: Итерирование по спискам и строкам',
                'code': '''
# Перебор списка
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit.upper())

# Перебор строки
word = "Hello"
for char in word:
    print(char)

# Перебор диапазона
for i in range(5):
    print(f"Число: {i}")

# Диапазон с началом и концом
for i in range(1, 4):
    print(i)  # 1, 2, 3

# Диапазон с шагом
for i in range(0, 10, 3):
    print(i)  # 0, 3, 6, 9
'''
            },
            {
                'title': 'Пример 2: Enumerate и Zip',
                'code': '''
# Enumerate - получить индекс и значение
colors = ["red", "green", "blue"]
for i, color in enumerate(colors):
    print(f"{i + 1}. {color}")

# Zip - объединить списки
names = ["Alice", "Bob", "Charlie"]
scores = [95, 87, 92]
for name, score in zip(names, scores):
    print(f"{name}: {score} баллов")

# Zip с тремя списками
list1 = [1, 2, 3]
list2 = ["a", "b", "c"]
list3 = ["x", "y", "z"]
for a, b, c in zip(list1, list2, list3):
    print(f"{a} {b} {c}")
'''
            },
            {
                'title': 'Пример 3: Break и Continue',
                'code': '''
# Break - выход из цикла
for i in range(10):
    if i == 5:
        print("Нашли 5, выходим")
        break
    print(i)

print("---")

# Continue - пропустить итерацию
for i in range(5):
    if i == 2:
        print("Пропускаем 2")
        continue
    print(i)

print("---")

# Поиск в списке
targets = [1, 2, 3, 4, 5]
for i, num in enumerate(targets):
    if num == 3:
        print(f"Найдено в позиции {i}")
        break
else:
    print("Не найдено")
'''
            },
            {
                'title': 'Пример 4: Вложенные циклы',
                'code': '''
# Таблица умножения
print("Таблица умножения:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}*{j}={i*j:2d}", end=" ")
    print()

print()

# Матрица
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for num in row:
        print(num, end=" ")
    print()

print()

# Поиск в матрице
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == 5:
            print(f"Найдено в позиции ({i}, {j})")
'''
            },
        ]
    },
    'while_loops': {
        'id': 'while_loops_comprehensive',
        'title': 'Циклы WHILE',
        'theory': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                       ЦИКЛ WHILE                                          ║
╚═══════════════════════════════════════════════════════════════════════════╝

СИНТАКСИС:
while условие:
    код

ПРИМЕР 1 - СЧЕТЧИК:
i = 0
while i < 5:
    print(i)
    i += 1
# Вывод: 0 1 2 3 4

ПРИМЕР 2 - ВВОД ПОЛЬЗОВАТЕЛЯ:
password = ""
while password != "secret":
    password = input("Введите пароль: ")
print("Добро пожаловать!")

ПРИМЕР 3 - BREAK И CONTINUE:
while True:
    user_input = input("Введите 'quit' для выхода: ")
    if user_input == "quit":
        break
    print(f"Вы ввели: {user_input}")

ПРИМЕР 4 - ELSE БЛОК:
count = 0
while count < 3:
    print(f"Попытка {count + 1}")
    count += 1
else:
    print("Все попытки использованы")

FOR VS WHILE:
# FOR - когда знаем количество итераций
for i in range(5):
    print(i)

# WHILE - когда не знаем количество итераций
i = 0
while i < 5:
    print(i)
    i += 1

ТИПИЧНЫЕ ОШИБКИ:

ОШИБКА 1 - БЕСКОНЕЧНЫЙ ЦИКЛ:
while True:
    print("Это будет выполняться вечно!")
    # Нужно добавить break!

ОШИБКА 2 - ЗАБЫЛИ ОБНОВИТЬ ПЕРЕМЕННУЮ:
x = 0
while x < 5:
    print(x)
    # x += 1  забыли!
# Бесконечный цикл!

РЕШЕНИЕ:
x = 0
while x < 5:
    print(x)
    x += 1
''',
        'examples': [
            {
                'title': 'Пример 1: Простой while цикл',
                'code': '''
# Счетчик
count = 0
while count < 5:
    print(f"Счет: {count}")
    count += 1

print("---")

# Уменьшение
num = 5
while num > 0:
    print(num)
    num -= 1
print("Пуск!")

print("---")

# Проверка условия
sum_val = 0
while sum_val < 50:
    sum_val += 10
    print(f"Сумма: {sum_val}")
'''
            },
            {
                'title': 'Пример 2: Интерактивный ввод',
                'code': '''
# Угадай число
target = 5
guess = None

while guess != target:
    guess = int(input("Угадай число (1-10): "))
    if guess < target:
        print("Слишком маленькое!")
    elif guess > target:
        print("Слишком большое!")
    else:
        print("Правильно!")

print("---")

# Калькулятор
while True:
    operation = input("Введите операцию (+, -, *, /), или 'выход': ")
    if operation == "выход":
        break
    a = float(input("Первое число: "))
    b = float(input("Второе число: "))
    if operation == "+":
        print(f"Результат: {a + b}")
    elif operation == "-":
        print(f"Результат: {a - b}")
    elif operation == "*":
        print(f"Результат: {a * b}")
    elif operation == "/":
        if b != 0:
            print(f"Результат: {a / b}")
        else:
            print("Деление на ноль!")
    print()
'''
            },
        ]
    },
}

# ==============================================================================
# FUNCTIONS SECTION - ФУНКЦИИ (30 KB)
# ==============================================================================

FUNCTIONS_SECTION = {
    'basics': {
        'theory': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                       ФУНКЦИИ                                             ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. ОПРЕДЕЛЕНИЕ ФУНКЦИИ
══════════════════════════════════════════════════════════════════════════
def function_name(parameters):
    """Описание функции (docstring)"""
    code
    return result

ПРИМЕР:
def greet(name):
    """Приветствовать человека"""
    return f"Hello, {name}!"

message = greet("Alice")
print(message)  # Hello, Alice!


2. ПАРАМЕТРЫ И АРГУМЕНТЫ
══════════════════════════════════════════════════════════════════════════

ПОЗИЦИОННЫЕ АРГУМЕНТЫ:
def add(a, b):
    return a + b

result = add(5, 3)  # 8

ПАРАМЕТРЫ ПО УМОЛЧАНИЮ:
def greet(name="World"):
    return f"Hello, {name}!"

greet()           # "Hello, World!"
greet("Alice")    # "Hello, Alice!"

ИМЕНОВАННЫЕ АРГУМЕНТЫ:
def describe_person(name, age, city):
    return f"{name}, {age}, {city}"

describe_person("Alice", 25, "NYC")
describe_person(name="Alice", age=25, city="NYC")
describe_person(age=25, name="Alice", city="NYC")  # Порядок не важен

*ARGS - ПЕРЕМЕННОЕ КОЛИЧЕСТВО АРГУМЕНТОВ:
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

sum_all(1, 2, 3)       # 6
sum_all(1, 2, 3, 4, 5) # 15

**KWARGS - ИМЕНОВАННЫЕ АРГУМЕНТЫ:
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="NYC")
# name: Alice
# age: 25
# city: NYC

КОМБИНИРОВАНИЕ:
def func(pos_arg, *args, keyword_arg=None, **kwargs):
    print(f"pos_arg: {pos_arg}")
    print(f"args: {args}")
    print(f"keyword_arg: {keyword_arg}")
    print(f"kwargs: {kwargs}")


3. RETURN ЗНАЧЕНИЕ
══════════════════════════════════════════════════════════════════════════

ВОЗВРАТ ОДНОГО ЗНАЧЕНИЯ:
def square(x):
    return x ** 2

print(square(5))  # 25

ВОЗВРАТ НЕСКОЛЬКИХ ЗНАЧЕНИЙ:
def get_coordinates():
    return (10, 20)

x, y = get_coordinates()  # x = 10, y = 20

ВОЗВРАТ НИЧЕГО:
def say_hello(name):
    print(f"Hello, {name}!")
    # Нет return, функция возвращает None

SAY_HELLO("Alice")


4. ОБЛАСТЬ ВИДИМОСТИ (SCOPE)
══════════════════════════════════════════════════════════════════════════

ЛОКАЛЬНАЯ ПЕРЕМЕННАЯ:
def func():
    x = 10  # Локальная
    print(x)

func()      # 10
print(x)    # NameError! x не существует вне функции

ГЛОБАЛЬНАЯ ПЕРЕМЕННАЯ:
x = 10      # Глобальная

def func():
    print(x)  # Может читать глобальную переменную

func()      # 10

ИЗМЕНЕНИЕ ГЛОБАЛЬНОЙ ПЕРЕМЕННОЙ:
x = 10

def func():
    global x  # Объявить что используем глобальную
    x = 20

func()
print(x)    # 20

ПРАВИЛО LEGB:
L - Local (локальная область функции)
E - Enclosing (вложенные функции)
G - Global (глобальная область модуля)
B - Built-in (встроенная область Python)


5. ДОКУМЕНТИРОВАНИЕ (DOCSTRINGS)
══════════════════════════════════════════════════════════════════════════

def calculate_area(width, height):
    """
    Вычисляет площадь прямоугольника.
    
    Args:
        width (float): ширина прямоугольника
        height (float): высота прямоугольника
    
    Returns:
        float: площадь прямоугольника
    
    Example:
        >>> calculate_area(5, 3)
        15
    """
    return width * height

help(calculate_area)  # Показать документацию

ТИПЫ DOCSTRINGS:
- Google style
- NumPy style
- Sphinx style
- RST style


6. TYPE HINTS (АННОТАЦИИ ТИПОВ)
══════════════════════════════════════════════════════════════════════════

ПРОСТЫЕ ТИПЫ:
def add(a: int, b: int) -> int:
    return a + b

СЛОЖНЫЕ ТИПЫ:
from typing import List, Dict, Optional, Union

def process_items(items: List[str]) -> Dict[str, int]:
    return {item: len(item) for item in items}

def find_user(user_id: int) -> Optional[Dict]:
    if user_id > 0:
        return {"id": user_id}
    return None

def convert(value: Union[int, str]) -> str:
    return str(value)


7. LAMBDA ФУНКЦИИ (АНОНИМНЫЕ)
══════════════════════════════════════════════════════════════════════════

СИНТАКСИС:
lambda аргументы: выражение

ПРИМЕРЫ:
square = lambda x: x ** 2
print(square(5))  # 25

add = lambda x, y: x + y
print(add(3, 4))  # 7

# С условием
absolute = lambda x: x if x >= 0 else -x
print(absolute(-5))  # 5

# С MAP
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# С FILTER
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]

# С SORTED
students = [("Alice", 25), ("Bob", 20), ("Charlie", 23)]
sorted_students = sorted(students, key=lambda x: x[1])


8. ДЕКОРАТОРЫ
══════════════════════════════════════════════════════════════════════════

Декоратор - функция которая модифицирует другую функцию.

ПРОСТОЙ ДЕКОРАТОР:
def my_decorator(func):
    def wrapper():
        print("До")
        func()
        print("После")
    return wrapper

@my_decorator
def hello():
    print("Hello!")

hello()
# Вывод:
# До
# Hello!
# После

ДЕКОРАТОР С АРГУМЕНТАМИ:
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Вызов функции: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

add(5, 3)

ВСТРОЕННЫЕ ДЕКОРАТОРЫ:
@property      # Используется как атрибут
@classmethod   # Метод класса
@staticmethod  # Статический метод


9. ГЕНЕРАТОРЫ (YIELD)
══════════════════════════════════════════════════════════════════════════

Функция которая возвращает значения по одному (лениво).

ПРИМЕР:
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for num in countdown(5):
    print(num)  # 5, 4, 3, 2, 1

ПРЕИМУЩЕСТВА:
- Экономит память (не создает весь список)
- Лениво вычисляет значения
- Может быть бесконечным

ФИБОНАЧЧИ:
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

for fib in fibonacci(7):
    print(fib)  # 0 1 1 2 3 5 8


10. РЕКУРСИЯ
══════════════════════════════════════════════════════════════════════════

Функция которая вызывает саму себя.

ФАКТОРИАЛ:
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120

ФИБОНАЧЧИ (рекурсивно):
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(6))  # 8

ПРОБЛЕМА: Неэффективно! Много повторных вычислений.

РЕШЕНИЕ - MEMOIZATION:
memo = {}

def fib_memo(n):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return memo[n]

print(fib_memo(100))  # Очень быстро!
''',
    },
}

# ==============================================================================
# OOP SECTION - ОБЪЕКТНО-ОРИЕНТИРОВАННОЕ ПРОГРАММИРОВАНИЕ (35 KB)
# ==============================================================================

OOP_SECTION = {
    'classes': {
        'theory': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                       КЛАССЫ И ООП                                        ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. КЛАСС - ШАБЛОН ОБЪЕКТА
══════════════════════════════════════════════════════════════════════════

СИНТАКСИС:
class ClassName:
    def __init__(self, параметры):
        self.attribute = значение
    
    def method(self):
        код

ПРИМЕР:
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} says Woof!"

# Создание объекта
dog = Dog("Buddy", 3)
print(dog.name)      # Buddy
print(dog.bark())    # Buddy says Woof!


2. МЕТОДЫ
══════════════════════════════════════════════════════════════════════════

ИНСТАНС-МЕТОД:
class Person:
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        return f"Hello, I'm {self.name}"

p = Person("Alice")
print(p.greet())  # Hello, I'm Alice

КЛАССОВЫЙ МЕТОД:
class Counter:
    count = 0
    
    def __init__(self):
        Counter.count += 1
    
    @classmethod
    def get_count(cls):
        return cls.count

c1 = Counter()
c2 = Counter()
print(Counter.get_count())  # 2

СТАТИЧЕСКИЙ МЕТОД:
class Math:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b

print(Math.add(5, 3))      # 8
print(Math.multiply(5, 3)) # 15


3. НАСЛЕДОВАНИЕ
══════════════════════════════════════════════════════════════════════════

БАЗОВЫЙ КЛАСС:
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "Some sound"

ПРОИЗВОДНЫЙ КЛАСС:
class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

dog = Dog("Buddy")
print(dog.speak())  # Buddy says Woof!

cat = Cat("Whiskers")
print(cat.speak())  # Whiskers says Meow!

МНОЖЕСТВЕННОЕ НАСЛЕДОВАНИЕ:
class Flyable:
    def fly(self):
        return "Flying!"

class Swimmable:
    def swim(self):
        return "Swimming!"

class Duck(Flyable, Swimmable):
    pass

duck = Duck()
print(duck.fly())   # Flying!
print(duck.swim())  # Swimming!


4. ПОЛИМОРФИЗМ
══════════════════════════════════════════════════════════════════════════

ОДНА ФУНКЦИЯ - РАЗНОЕ ПОВЕДЕНИЕ:
animals = [Dog("Buddy"), Cat("Whiskers"), Dog("Max")]

for animal in animals:
    print(animal.speak())

# Buddy says Woof!
# Whiskers says Meow!
# Max says Woof!


5. ИНКАПСУЛЯЦИЯ
══════════════════════════════════════════════════════════════════════════

ПРИВАТНЫЕ ПЕРЕМЕННЫЕ (по соглашению):
class BankAccount:
    def __init__(self, balance):
        self._balance = balance
    
    def get_balance(self):
        return self._balance
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

account = BankAccount(1000)
print(account.get_balance())  # 1000
account.deposit(500)
print(account.get_balance())  # 1500


6. PROPERTY ДЕКОРАТОР
══════════════════════════════════════════════════════════════════════════

class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError("Radius must be positive")
        self._radius = value
    
    @property
    def area(self):
        return 3.14159 * self._radius ** 2

circle = Circle(5)
print(circle.area)      # 78.53975
circle.radius = 10      # Использует setter
print(circle.area)      # 314.159


7. МАГИЧЕСКИЕ МЕТОДЫ (__дандер__)
══════════════════════════════════════════════════════════════════════════

__init__:      Конструктор
__str__:       Строковое представление
__repr__:      Для разработчика
__len__:       Длина объекта
__eq__:        Равенство (==)
__lt__:        Меньше (<)
__add__:       Сложение (+)
__sub__:       Вычитание (-)
__mul__:       Умножение (*)
__contains__:  Оператор in
__getitem__:   Индексирование []
__call__:      Вызов как функция


ПРИМЕР:
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"({self.x}, {self.y})"
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    
    def __len__(self):
        return int((self.x**2 + self.y**2)**0.5)

v1 = Vector(3, 4)
v2 = Vector(1, 2)
v3 = v1 + v2    # __add__
v4 = v1 * 2     # __mul__
print(len(v1))  # 5 (__len__)


8. АБСТРАКТНЫЕ КЛАССЫ
══════════════════════════════════════════════════════════════════════════

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

rect = Rectangle(5, 3)
print(rect.area())      # 15
print(rect.perimeter()) # 16

# Shape()  # TypeError: Can't instantiate abstract class


9. COMPOSITION VS НАСЛЕДОВАНИЕ
══════════════════════════════════════════════════════════════════════════

НАСЛЕДОВАНИЕ:
class Vehicle:
    def move(self):
        return "Moving"

class Car(Vehicle):
    pass

car = Car()
print(car.move())  # Moving

COMPOSITION (ПРЕДПОЧТИТЕЛЬНЕЕ):
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()
    
    def start(self):
        return self.engine.start()

car = Car()
print(car.start())  # Engine started


10. DATACLASS (Python 3.7+)
══════════════════════════════════════════════════════════════════════════

from dataclasses import dataclass

@dataclass
class Person:
    name: str
    age: int
    email: str
    
    def __str__(self):
        return f"{self.name} ({self.age}) - {self.email}"

p = Person("Alice", 25, "alice@example.com")
print(p)  # Alice (25) - alice@example.com
''',
    },
}

# ==============================================================================
# EXCEPTIONS SECTION - ОБРАБОТКА ИСКЛЮЧЕНИЙ (15 KB)
# ==============================================================================

EXCEPTIONS_SECTION = {
    'theory': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    ОБРАБОТКА ИСКЛЮЧЕНИЙ                                    ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. ЧТО ТАКОЕ ИСКЛЮЧЕНИЕ?
══════════════════════════════════════════════════════════════════════════
Исключение - это ошибка во время выполнения программы.

ТИПИЧНЫЕ ИСКЛЮЧЕНИЯ:
- ValueError:      Неправильное значение
- TypeError:       Неправильный тип данных
- IndexError:      Индекс вне границ списка
- KeyError:        Ключ не найден в словаре
- ZeroDivisionError: Деление на ноль
- FileNotFoundError: Файл не найден
- AttributeError:  Атрибут не найден
- ImportError:     Модуль не импортирован


2. TRY-EXCEPT БЛОК
══════════════════════════════════════════════════════════════════════════

СИНТАКСИС:
try:
    # Код который может вызвать ошибку
except ExceptionType:
    # Код для обработки ошибки

ПРИМЕР 1 - ДЕЛЕНИЕ НА НОЛЬ:
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Нельзя делить на ноль!")

ПРИМЕР 2 - ПРЕОБРАЗОВАНИЕ ТИПА:
try:
    number = int("hello")
except ValueError:
    print("Это не число!")

ПРИМЕР 3 - ИНДЕКС:
try:
    lst = [1, 2, 3]
    print(lst[10])
except IndexError:
    print("Индекс вне границ!")


3. НЕСКОЛЬКО EXCEPT БЛОКОВ
══════════════════════════════════════════════════════════════════════════

try:
    # код
except ValueError:
    print("ValueError")
except TypeError:
    print("TypeError")
except IndexError:
    print("IndexError")

ЛОВИТЬ НЕСКОЛЬКО ИСКЛЮЧЕНИЙ:
try:
    # код
except (ValueError, TypeError):
    print("ValueError или TypeError")

ЛОВИТЬ ВСЕ ИСКЛЮЧЕНИЯ:
try:
    # код
except Exception as e:
    print(f"Ошибка: {e}")


4. ELSE И FINALLY
══════════════════════════════════════════════════════════════════════════

ELSE - выполняется если не было ошибки:
try:
    number = int("123")
except ValueError:
    print("Ошибка!")
else:
    print(f"Успех! Число: {number}")

FINALLY - выполняется в любом случае:
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Деление на ноль!")
finally:
    print("Очистка ресурсов")


5. ПОЛУЧЕНИЕ ИНФОРМАЦИИ ОБ ОШИБКЕ
══════════════════════════════════════════════════════════════════════════

try:
    x = 10 / 0
except ZeroDivisionError as e:
    print(f"Тип ошибки: {type(e)}")
    print(f"Сообщение: {e}")
    print(f"Аргументы: {e.args}")

ТРАССИРОВКА ОШИБКИ:
import traceback

try:
    result = 10 / 0
except Exception:
    traceback.print_exc()


6. СОЗДАНИЕ СОБСТВЕННЫХ ИСКЛЮЧЕНИЙ
══════════════════════════════════════════════════════════════════════════

class CustomError(Exception):
    pass

def validate_age(age):
    if age < 0:
        raise CustomError("Возраст не может быть отрицательным!")
    if age > 150:
        raise CustomError("Возраст слишком большой!")
    return age

try:
    validate_age(-5)
except CustomError as e:
    print(f"Ошибка валидации: {e}")


7. WITH - CONTEXT MANAGER
══════════════════════════════════════════════════════════════════════════

ОТКРЫТИЕ ФАЙЛА:
with open("file.txt", "r") as f:
    content = f.read()
# Файл автоматически закрывается

БЕЗ WITH (опасно - может остаться открыт):
f = open("file.txt", "r")
content = f.read()
f.close()  # Нужно не забыть!


8. ТИПИЧНЫЕ ОШИБКИ
══════════════════════════════════════════════════════════════════════════

ОШИБКА 1 - ЛОВИТЬ ВСЕ ИСКЛЮЧЕНИЯ:
try:
    # код
except:  # Плохо! Ловит все, даже KeyboardInterrupt
    pass

ПРАВИЛЬНО:
try:
    # код
except Exception:
    pass

ОШИБКА 2 - НЕ ЛОГИРОВАТЬ ОШИБКУ:
try:
    result = 10 / 0
except ZeroDivisionError:
    pass  # Молча игнорируем ошибку!

ПРАВИЛЬНО:
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Ошибка: {e}")
    # Или логируем: logger.error(e)

ОШИБКА 3 - ПОДНИМАТЬ ИСКЛЮЧЕНИЕ БЕЗ КОНТЕКСТА:
try:
    result = 10 / 0
except ZeroDivisionError:
    raise Exception("Ошибка!")  # Теряем контекст

ПРАВИЛЬНО:
try:
    result = 10 / 0
except ZeroDivisionError as e:
    raise Exception("Ошибка!") from e  # Сохраняем контекст
''',
}

# ==============================================================================
# ФАЙЛЫ И РАБОТА С I/O (20 KB)
# ==============================================================================

FILES_IO_SECTION = {
    'theory': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    РАБОТА С ФАЙЛАМИ                                       ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. ОТКРЫТИЕ ФАЙЛА
══════════════════════════════════════════════════════════════════════════

СИНТАКСИС:
open(filename, mode, encoding)

РЕЖИМЫ:
'r'   - чтение (Read)
'w'   - запись (Write) - перезаписывает файл
'a'   - добавление (Append) - добавляет в конец
'r+'  - чтение и запись
'x'   - создание - ошибка если существует

КОДИРОВКИ:
'utf-8'   - Unicode (рекомендуется для текста)
'ascii'   - ASCII
'latin-1' - Latin


2. ЧТЕНИЕ ФАЙЛА
══════════════════════════════════════════════════════════════════════════

СПОСОБ 1 - ВЕСЬ ФАЙЛ:
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)

СПОСОБ 2 - ПОСТРОЧНО:
with open("file.txt", "r") as f:
    for line in f:
        print(line.strip())

СПОСОБ 3 - СПИСОК СТРОК:
with open("file.txt", "r") as f:
    lines = f.readlines()
for line in lines:
    print(line.strip())

СПОСОБ 4 - ПОСТРОЧНОЕ ИТЕРИРОВАНИЕ:
with open("file.txt", "r") as f:
    for line_num, line in enumerate(f, 1):
        print(f"{line_num}: {line.strip()}")


3. ЗАПИСЬ В ФАЙЛ
══════════════════════════════════════════════════════════════════════════

СПОСОБ 1 - ЗАПИСЬ СТРОКИ:
with open("output.txt", "w") as f:
    f.write("Hello, World!")

СПОСОБ 2 - ЗАПИСЬ НЕСКОЛЬКИХ СТРОК:
with open("output.txt", "w") as f:
    f.write("Line 1\\n")
    f.write("Line 2\\n")
    f.write("Line 3\\n")

СПОСОБ 3 - WRITELINES:
with open("output.txt", "w") as f:
    lines = ["Line 1\\n", "Line 2\\n", "Line 3\\n"]
    f.writelines(lines)

СПОСОБ 4 - ДОБАВЛЕНИЕ (APPEND):
with open("output.txt", "a") as f:
    f.write("New line\\n")


4. РАБОТА С JSON
══════════════════════════════════════════════════════════════════════════

СОХРАНЕНИЕ:
import json

data = {
    "name": "Alice",
    "age": 25,
    "hobbies": ["reading", "coding"]
}

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

ЗАГРУЗКА:
with open("data.json", "r") as f:
    loaded_data = json.load(f)
print(loaded_data["name"])  # Alice

СТРОКА JSON:
json_string = json.dumps(data)
loaded = json.loads(json_string)


5. РАБОТА С CSV
══════════════════════════════════════════════════════════════════════════

import csv

ЗАПИСЬ:
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Alice", 25, "NYC"])
    writer.writerow(["Bob", 30, "LA"])

ЧТЕНИЕ:
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

ЧТЕНИЕ КАК СЛОВАРЬ:
with open("data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["Name"], row["Age"])


6. РАБОТА С ПУТЯМИ
══════════════════════════════════════════════════════════════════════════

from pathlib import Path

СОЗДАНИЕ ПУТИ:
p = Path("folder/subfolder/file.txt")

СВОЙСТВА:
p.name         # "file.txt"
p.stem         # "file"
p.suffix       # ".txt"
p.parent       # "folder/subfolder"
p.absolute()   # Полный путь

ПРОВЕРКА:
p.exists()     # True/False
p.is_file()    # True/False
p.is_dir()     # True/False

СОЗДАНИЕ:
Path("new_folder").mkdir(exist_ok=True)

УДАЛЕНИЕ:
p.unlink()     # Удалить файл

СПИСОК ФАЙЛОВ:
folder = Path(".")
for file in folder.glob("*.txt"):
    print(file)
''',
}

# ==============================================================================
# МОДУЛИ И ПАКЕТЫ (12 KB)
# ==============================================================================

MODULES_PACKAGES = {
    'theory': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    МОДУЛИ И ПАКЕТЫ                                        ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. ЧТО ТАКОЕ МОДУЛЬ?
══════════════════════════════════════════════════════════════════════════
Модуль - это файл Python с расширением .py

МОДУЛЬ my_module.py:
def greet(name):
    return f"Hello, {name}!"

def goodbye(name):
    return f"Goodbye, {name}!"

ИСПОЛЬЗОВАНИЕ:
import my_module
print(my_module.greet("Alice"))

ИЛИ:
from my_module import greet
print(greet("Alice"))

ИЛИ:
from my_module import *
print(greet("Alice"))


2. ВСТРОЕННЫЕ МОДУЛИ
══════════════════════════════════════════════════════════════════════════

MATH:
import math
math.pi      # 3.141592653589793
math.sqrt(16)  # 4.0
math.ceil(3.2) # 4
math.floor(3.8) # 3

RANDOM:
import random
random.randint(1, 10)  # Случайное целое число от 1 до 10
random.choice([1, 2, 3])  # Случайный элемент из списка
random.shuffle(list)  # Перемешать список

DATETIME:
from datetime import datetime, timedelta
now = datetime.now()
print(now)  # 2024-01-15 10:30:45.123456

COLLECTIONS:
from collections import Counter, defaultdict
c = Counter("hello")  # Counter({'l': 2, 'h': 1, 'e': 1, 'o': 1})

ITERTOOLS:
from itertools import combinations, permutations
list(combinations([1, 2, 3], 2))  # [(1, 2), (1, 3), (2, 3)]


3. ПАКЕТЫ
══════════════════════════════════════════════════════════════════════════
Пакет - это папка с модулями и файлом __init__.py

СТРУКТУРА:
my_package/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py

ИСПОЛЬЗОВАНИЕ:
from my_package import module1
from my_package.subpackage import module3
from my_package.module1 import function_name


4. PIP - МЕНЕДЖЕР ПАКЕТОВ
══════════════════════════════════════════════════════════════════════════

УСТАНОВКА ПАКЕТА:
pip install package_name

УДАЛЕНИЕ:
pip uninstall package_name

СПИСОК УСТАНОВЛЕННЫХ:
pip list

ОБНОВЛЕНИЕ:
pip install --upgrade package_name

REQUIREMENTS.TXT:
pip freeze > requirements.txt
pip install -r requirements.txt


5. __NAME__ == "__MAIN__"
══════════════════════════════════════════════════════════════════════════

# my_module.py
def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(greet("Alice"))  # Выполнится только при запуске скрипта
    # Не выполнится если модуль импортирован

ИСПОЛЬЗОВАНИЕ:
# Если запустить: python my_module.py
# То выполнится код в блоке if

# Если импортировать: import my_module
# То блок if не выполнится


6. ПОПУЛЯРНЫЕ БИБЛИОТЕКИ
══════════════════════════════════════════════════════════════════════════

NumPy:         Работа с массивами
Pandas:        Анализ данных
Matplotlib:    Визуализация
Scikit-learn:  Машинное обучение
TensorFlow:    Глубокое обучение
PyTorch:       Глубокое обучение
Requests:      HTTP запросы
Flask:         Веб-фреймворк
Django:        Веб-фреймворк
Pytest:        Тестирование
''',
}

# ==============================================================================
# ЭКСПОРТ
# ==============================================================================

EXTENDED_CONTENT = {
    'loops': LOOPS_SECTION,
    'functions': FUNCTIONS_SECTION,
    'oop': OOP_SECTION,
    'exceptions': EXCEPTIONS_SECTION,
    'files_io': FILES_IO_SECTION,
    'modules_packages': MODULES_PACKAGES,
}

__all__ = ['EXTENDED_CONTENT', 'LOOPS_SECTION', 'FUNCTIONS_SECTION', 'OOP_SECTION',
           'EXCEPTIONS_SECTION', 'FILES_IO_SECTION', 'MODULES_PACKAGES']
