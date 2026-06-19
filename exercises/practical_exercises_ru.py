# ПРАКТИЧЕСКИЕ УПРАЖНЕНИЯ v4.1 (50+ упражнений)
# Структурировано по уровням и темам

PRACTICAL_EXERCISES = {
    'beginner': {
        '1. Введение': [
            {
                'id': 'intro_1',
                'title': 'Первая программа',
                'difficulty': 'Easy',
                'description': 'Создайте программу, которая выводит "Hello, Python!" на экран',
                'example_code': 'print("Hello, Python!")',
                'test_cases': [
                    {'input': '', 'expected_output': 'Hello, Python!'}
                ],
                'hints': ['Используйте функцию print()', 'Текст помещается в кавычки'],
                'solution': 'print("Hello, Python!")',
                'explanation': 'print() - встроенная функция, которая выводит текст на экран'
            },
            {
                'id': 'intro_2',
                'title': 'Вывод нескольких строк',
                'difficulty': 'Easy',
                'description': 'Выведите ваше имя на первой строке и возраст на второй',
                'example_code': 'print("Иван")\nprint(25)',
                'test_cases': [
                    {'input': '', 'expected_output': 'Иван\n25'}
                ],
                'hints': ['Каждый print выводит на новую строку', 'Можно выводить текст и числа'],
                'solution': 'print("Иван")\nprint(25)',
                'explanation': 'Каждый вызов print() создаёт новую строку'
            }
        ],
        '2. Переменные и типы': [
            {
                'id': 'var_1',
                'title': 'Создание переменных',
                'difficulty': 'Easy',
                'description': 'Создайте переменные для имени, возраста и города. Выведите их.',
                'example_code': 'name = "Alice"\nage = 25\nprint(name)\nprint(age)',
                'test_cases': [
                    {'input': '', 'expected_output': 'Alice\n25'}
                ],
                'hints': ['Используйте = для присваивания', 'Имена переменных начинаются с буквы'],
                'solution': 'name = "Мария"\nage = 30\ncity = "Москва"\nprint(name)\nprint(age)\nprint(city)',
                'explanation': 'Переменные хранят значения, которые можно использовать позже'
            },
            {
                'id': 'var_2',
                'title': 'Преобразование типов',
                'difficulty': 'Medium',
                'description': 'Получите возраст пользователя как строку, преобразуйте в число и добавьте 1',
                'example_code': 'age_str = "25"\nage_int = int(age_str)\nprint(age_int + 1)',
                'test_cases': [
                    {'input': '', 'expected_output': '26'}
                ],
                'hints': ['Используйте int() для преобразования строки в число', 'input() возвращает строку'],
                'solution': 'age_str = input("Введите возраст: ")\nage = int(age_str)\nprint(age + 1)',
                'explanation': 'int() преобразует строку в целое число'
            }
        ],
        '3. Строки': [
            {
                'id': 'str_1',
                'title': 'Объединение строк',
                'difficulty': 'Easy',
                'description': 'Объедините две строки "Hello" и "World" с пробелом',
                'example_code': 'greeting = "Hello" + " " + "World"\nprint(greeting)',
                'test_cases': [
                    {'input': '', 'expected_output': 'Hello World'}
                ],
                'hints': ['Используйте + для объединения', 'Не забудьте пробел'],
                'solution': 'greeting = "Hello" + " " + "World"\nprint(greeting)',
                'explanation': 'Оператор + объединяет строки (конкатенация)'
            },
            {
                'id': 'str_2',
                'title': 'Длина строки',
                'difficulty': 'Easy',
                'description': 'Найдите длину слова "Python"',
                'example_code': 'word = "Python"\nprint(len(word))',
                'test_cases': [
                    {'input': '', 'expected_output': '6'}
                ],
                'hints': ['Используйте функцию len()', 'len() работает со строками и списками'],
                'solution': 'word = "Python"\nprint(len(word))',
                'explanation': 'len() возвращает количество символов в строке'
            }
        ],
        '4. Списки': [
            {
                'id': 'list_1',
                'title': 'Создание списка',
                'difficulty': 'Easy',
                'description': 'Создайте список чисел [1, 2, 3, 4, 5] и выведите первый элемент',
                'example_code': 'numbers = [1, 2, 3, 4, 5]\nprint(numbers[0])',
                'test_cases': [
                    {'input': '', 'expected_output': '1'}
                ],
                'hints': ['Список создаётся с квадратными скобками', 'Индексирование начинается с 0'],
                'solution': 'numbers = [1, 2, 3, 4, 5]\nprint(numbers[0])',
                'explanation': 'numbers[0] - первый элемент списка'
            },
            {
                'id': 'list_2',
                'title': 'Добавление элемента',
                'difficulty': 'Easy',
                'description': 'Создайте список, добавьте новый элемент и выведите',
                'example_code': 'fruits = ["яблоко", "банан"]\nfruits.append("апельсин")\nprint(fruits)',
                'test_cases': [
                    {'input': '', 'expected_output': "['яблоко', 'банан', 'апельсин']"}
                ],
                'hints': ['Используйте метод append()', 'append добавляет в конец'],
                'solution': 'fruits = ["яблоко", "банан"]\nfruits.append("груша")\nprint(fruits)',
                'explanation': 'append() добавляет элемент в конец списка'
            }
        ],
        '5. Условия': [
            {
                'id': 'cond_1',
                'title': 'If-else',
                'difficulty': 'Easy',
                'description': 'Проверьте, число ли 10 больше 5',
                'example_code': 'if 10 > 5:\n    print("Да")\nelse:\n    print("Нет")',
                'test_cases': [
                    {'input': '', 'expected_output': 'Да'}
                ],
                'hints': ['Используйте if и else', 'Не забудьте двоеточие и отступ'],
                'solution': 'if 10 > 5:\n    print("Да")\nelse:\n    print("Нет")',
                'explanation': 'if выполняется если условие истинно'
            }
        ]
    },
    'intermediate': {
        '6. Функции': [
            {
                'id': 'func_1',
                'title': 'Простая функция',
                'difficulty': 'Medium',
                'description': 'Напишите функцию, которая возвращает квадрат числа',
                'example_code': 'def square(x):\n    return x * x\nprint(square(5))',
                'test_cases': [
                    {'input': '', 'expected_output': '25'}
                ],
                'hints': ['Используйте def для определения', 'Используйте return для результата'],
                'solution': 'def square(x):\n    return x * x\nprint(square(5))',
                'explanation': 'Функция выполняет блок кода и возвращает результат'
            }
        ],
        '7. Циклы': [
            {
                'id': 'loop_1',
                'title': 'Цикл for',
                'difficulty': 'Medium',
                'description': 'Выведите числа от 1 до 5 используя цикл for',
                'example_code': 'for i in range(1, 6):\n    print(i)',
                'test_cases': [
                    {'input': '', 'expected_output': '1\n2\n3\n4\n5'}
                ],
                'hints': ['Используйте range()', 'range(1, 6) даёт 1, 2, 3, 4, 5'],
                'solution': 'for i in range(1, 6):\n    print(i)',
                'explanation': 'for повторяет код для каждого элемента'
            }
        ]
    },
    'advanced': {
        '8. ООП': [
            {
                'id': 'oop_1',
                'title': 'Простой класс',
                'difficulty': 'Hard',
                'description': 'Создайте класс Person с методом greet',
                'example_code': 'class Person:\n    def __init__(self, name):\n        self.name = name\n    def greet(self):\n        return "Привет, " + self.name\n\np = Person("Иван")\nprint(p.greet())',
                'test_cases': [
                    {'input': '', 'expected_output': 'Привет, Иван'}
                ],
                'hints': ['Используйте class', '__init__ - конструктор', 'self ссылается на объект'],
                'solution': 'class Person:\n    def __init__(self, name):\n        self.name = name\n    def greet(self):\n        return "Привет, " + self.name\n\np = Person("Иван")\nprint(p.greet())',
                'explanation': 'Класс - шаблон для создания объектов'
            }
        ]
    }
}

EXERCISES = PRACTICAL_EXERCISES
