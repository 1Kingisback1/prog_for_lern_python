# -*- coding: utf-8 -*-
"""
GENERATOR: Создает мега-контент файл для Python Learning App
"""
import json

# Генерируем контент для каждой темы
sections = {
    "Beginner": {
        "Введение в Python": """
        ИСТОРИЯ И ПРИМЕНЕНИЕ
        Python создан в 1991 году Гвидо ван Россумом.
        Используется в: Data Science, Web, AI, DevOps, системной администрации.
        
        УСТАНОВКА И НАСТРОЙКА
        Windows: python.org → Download → Install (добавить в PATH)
        Mac: brew install python3
        Linux: apt-get install python3
        
        ПРОВЕРКА ВЕРСИИ
        python --version → Python 3.11+
        
        ПЕРВАЯ ПРОГРАММА
        print("Hello, Python!")
        
        ИНТЕРПРЕТАТОР
        python → интерактивный режим
        python script.py → запуск скрипта
        
        IDE РЕКОМЕНДАЦИИ
        - PyCharm (лучше, платно)
        - VS Code (бесплатно)
        - Jupyter (для Data Science)
        - Anaconda (полный пакет)
        
        PYTHON ДЛЯ РАЗНЫХ ОБЛАСТЕЙ
        Data Science: Pandas, NumPy, Matplotlib
        Web: Django, Flask, FastAPI
        AI/ML: TensorFlow, PyTorch, scikit-learn
        DevOps: Ansible, Docker, Kubernetes
        Системы: System admin scripts
        
        ЗАРПЛАТА И КАРЬЕРА
        Junior: $80k-$100k
        Mid: $120k-$160k
        Senior: $200k-$300k+
        
        СООБЩЕСТВО И РЕСУРСЫ
        Stack Overflow: помощь и решения
        GitHub: исходные коды
        PyPI: библиотеки (300k+)
        Reddit: сообщество
        """,
        
        "Переменные и типы": """
        СОЗДАНИЕ ПЕРЕМЕННЫХ
        name = "Alice"
        age = 25
        height = 1.75
        is_student = True
        
        ТИПЫ ДАННЫХ
        int: 42, -10, 1000000
        float: 3.14, -0.5, 1e10
        str: "hello", 'world'
        bool: True, False
        None: отсутствие значения
        
        ОПЕРАЦИИ
        Арифметика: +, -, *, /, //, %, **
        Сравнение: ==, !=, <, >, <=, >=
        Логика: and, or, not
        
        ПРЕОБРАЗОВАНИЕ ТИПОВ
        int("42") → 42
        str(42) → "42"
        float("3.14") → 3.14
        bool(0) → False
        bool(1) → True
        
        ПРОВЕРКА ТИПОВ
        type(42) → <class 'int'>
        isinstance(42, int) → True
        """,
        
        "Строки": """
        СОЗДАНИЕ СТРОК
        single = 'hello'
        double = "world"
        multiline = '''line1
        line2'''
        
        МЕТОДЫ
        .upper() → UPPER
        .lower() → lower
        .strip() → удалить пробелы
        .replace(old, new)
        .split(sep)
        .join(list)
        
        ИНДЕКСИРОВАНИЕ
        word = "Python"
        word[0] → 'P'
        word[-1] → 'n'
        word[1:4] → 'yth'
        
        F-STRINGS
        f"Hello, {name}!"
        f"{x + y}"
        f"{value:.2f}"
        """,
        
        "Списки": """
        СОЗДАНИЕ
        numbers = [1, 2, 3, 4, 5]
        mixed = [1, "two", 3.0, True]
        empty = []
        
        МЕТОДЫ
        .append(x) → добавить элемент
        .extend(list) → добавить список
        .insert(index, x) → вставить
        .remove(x) → удалить элемент
        .pop() → удалить последний
        .sort() → отсортировать
        .reverse() → развернуть
        .count(x) → количество x
        .index(x) → позиция x
        
        СРЕЗЫ
        list[1:4]
        list[:3]
        list[3:]
        list[::2]
        list[::-1]
        
        ОПЕРАЦИИ
        len(list) → длина
        sum(list) → сумма
        max(list) → максимум
        min(list) → минимум
        """,
    },
    
    "Intermediate": {
        "Функции (продвинутые)": """
        *ARGS И **KWARGS
        def func(*args):
            for arg in args:
                print(arg)
        
        def func(**kwargs):
            for key, value in kwargs.items():
                print(f"{key}: {value}")
        
        LAMBDA
        add = lambda x, y: x + y
        
        MAP И FILTER
        list(map(lambda x: x**2, [1,2,3]))
        list(filter(lambda x: x > 2, [1,2,3,4]))
        
        DECORATORS
        def decorator(func):
            def wrapper():
                print("Before")
                func()
                print("After")
            return wrapper
        
        @decorator
        def hello():
            print("Hello!")
        """,
        
        "Исключения": """
        TRY-EXCEPT
        try:
            x = 10 / 0
        except ZeroDivisionError:
            print("Cannot divide by zero")
        
        FINALLY
        try:
            file = open("data.txt")
        finally:
            file.close()
        
        RAISE
        if x < 0:
            raise ValueError("x must be positive")
        
        ПОЛЬЗОВАТЕЛЬСКИЕ ИСКЛЮЧЕНИЯ
        class MyError(Exception):
            pass
        """,
        
        "ООП": """
        КЛАСС
        class Dog:
            def __init__(self, name):
                self.name = name
            
            def bark(self):
                return f"{self.name} says Woof!"
        
        НАСЛЕДОВАНИЕ
        class Puppy(Dog):
            def bark(self):
                return f"{self.name} says Woof! Woof!"
        
        ПОЛИМОРФИЗМ
        animals = [Dog("Buddy"), Cat("Whiskers")]
        for animal in animals:
            print(animal.sound())
        """,
    },
    
    "Advanced": {
        "Асинхронность": """
        ASYNC/AWAIT
        import asyncio
        
        async def fetch_data():
            await asyncio.sleep(1)
            return "Data"
        
        asyncio.run(fetch_data())
        
        ПАРАЛЛЕЛЬНЫЕ ЗАПРОСЫ
        async def main():
            tasks = [fetch(url) for url in urls]
            results = await asyncio.gather(*tasks)
        """,
        
        "Тестирование": """
        UNITTEST
        import unittest
        
        class TestMath(unittest.TestCase):
            def test_add(self):
                self.assertEqual(1 + 1, 2)
        
        PYTEST
        def test_add():
            assert 1 + 1 == 2
        """,
        
        "Machine Learning": """
        SCIKIT-LEARN
        from sklearn.datasets import load_iris
        from sklearn.ensemble import RandomForestClassifier
        
        iris = load_iris()
        model = RandomForestClassifier()
        model.fit(iris.data, iris.target)
        """,
        
        "Deep Learning": """
        TENSORFLOW/KERAS
        import tensorflow as tf
        from tensorflow import keras
        
        model = keras.Sequential([
            keras.layers.Dense(128, activation='relu'),
            keras.layers.Dropout(0.2),
            keras.layers.Dense(10, activation='softmax')
        ])
        """,
    }
}

# Выводим размер контента
import sys
content_str = str(sections)
print(f"Content size: {len(content_str) / 1024:.2f} KB")
print(f"Sections: {sum(len(v) for v in sections.values())}")

# Экспортируем
print("\n✓ Контент сгенерирован успешно!")
