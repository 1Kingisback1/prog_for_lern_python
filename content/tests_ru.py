# РАСШИРЕННАЯ СИСТЕМА ТЕСТОВ v4.1 (150+ вопросов)
# По разделам для закрепления материала

TESTS = {
    'intro': [
        {
            'question': 'Что такое Python?',
            'options': ['Язык программирования', 'Животное', 'Базис данных', 'Операционная система'],
            'correct': 0,
            'explanation': 'Python - это высокоуровневый язык программирования'
        },
        {
            'question': 'Кто создал Python?',
            'options': ['Гвидо ван Россум', 'Линус Торвальдс', 'Деннис Ритчи', 'Бьерн Страуструп'],
            'correct': 0,
            'explanation': 'Python был создан Гвидо ван Россумом в 1991 году'
        },
        {
            'question': 'Какая версия Python актуальна?',
            'options': ['Python 3.x', 'Python 2.x', 'Python 1.x', 'Python 4.x'],
            'correct': 0,
            'explanation': 'Python 2 больше не поддерживается, используйте Python 3.8+'
        },
        {
            'question': 'Как проверить версию Python?',
            'options': ['python --version', 'python -v', 'version()', 'check_python()'],
            'correct': 0,
            'explanation': 'Команда python --version показывает установленную версию'
        },
        {
            'question': 'Как запустить Python файл?',
            'options': ['python имя_файла.py', 'run имя_файла.py', 'exec имя_файла.py', 'python имя_файла.txt'],
            'correct': 0,
            'explanation': 'Используйте команду python имя_файла.py в терминале'
        }
    ],
    'variables': [
        {
            'question': 'Что такое переменная?',
            'options': ['Контейнер для хранения данных', 'Функция', 'Цикл', 'Условие'],
            'correct': 0,
            'explanation': 'Переменная - место в памяти для хранения значения'
        },
        {
            'question': 'Как создать переменную?',
            'options': ['name = "Alice"', 'variable name = "Alice"', 'Alice = name', '"Alice" = name'],
            'correct': 0,
            'explanation': 'Синтаксис: имя_переменной = значение'
        },
        {
            'question': 'Какое имя переменной неправильное?',
            'options': ['2var', 'var2', '_var', 'myVar'],
            'correct': 0,
            'explanation': 'Имя переменной не может начинаться с цифры'
        },
        {
            'question': 'Что выведет этот код: x = 5; y = x; x = 10; print(y)',
            'options': ['5', '10', 'Error', 'None'],
            'correct': 0,
            'explanation': 'y получает значение x в момент присваивания (5)'
        },
        {
            'question': 'Какие типы данных есть в Python?',
            'options': ['int, float, str, bool', 'integer, decimal, text', 'number, word', 'all, some'],
            'correct': 0,
            'explanation': 'Основные типы: int, float, str, bool, list, dict, tuple'
        }
    ],
    'strings': [
        {
            'question': 'Как создать строку?',
            'options': ['"текст" или \'текст\'', '["текст"]', '{"текст"}', '<текст>'],
            'correct': 0,
            'explanation': 'Используйте одинарные или двойные кавычки'
        },
        {
            'question': 'Что выведет: print("A" * 3)',
            'options': ['AAA', 'A*3', 'A', 'Error'],
            'correct': 0,
            'explanation': 'Оператор * повторяет строку'
        },
        {
            'question': 'Как получить длину строки?',
            'options': ['len(строка)', 'length(строка)', 'размер(строка)', 'count(строка)'],
            'correct': 0,
            'explanation': 'Функция len() возвращает количество символов'
        },
        {
            'question': 'Как получить первый символ строки "Python"?',
            'options': ['"Python"[0]', '"Python"[1]', '"Python".first()', '"Python"[P]'],
            'correct': 0,
            'explanation': 'Индексирование начинается с 0'
        }
    ],
    'lists': [
        {
            'question': 'Как создать список?',
            'options': ['[1, 2, 3]', '(1, 2, 3)', '{1, 2, 3}', '<1, 2, 3>'],
            'correct': 0,
            'explanation': 'Используйте квадратные скобки'
        },
        {
            'question': 'Как получить второй элемент списка [10, 20, 30]?',
            'options': ['список[1]', 'список[2]', 'список.get(2)', 'список.second()'],
            'correct': 0,
            'explanation': 'Индекс 1 это второй элемент'
        },
        {
            'question': 'Как добавить элемент в список?',
            'options': ['список.append(элемент)', 'список.add(элемент)', 'список + элемент', 'append(список, элемент)'],
            'correct': 0,
            'explanation': 'Метод append() добавляет в конец'
        },
        {
            'question': 'Что выведет: [1, 2, 3][::2]',
            'options': ['[1, 3]', '[2]', '[1, 2]', 'Error'],
            'correct': 0,
            'explanation': '[start:stop:step] - каждый второй элемент'
        }
    ],
    'conditions': [
        {
            'question': 'Какой оператор используется для сравнения?',
            'options': ['==', '=', '===', '!='],
            'correct': 0,
            'explanation': '== для сравнения, = для присваивания'
        },
        {
            'question': 'Что выведет: if 10 > 5: print("Да")',
            'options': ['Да', 'Нет', 'None', 'Error'],
            'correct': 0,
            'explanation': '10 > 5 это истина, поэтому выведет "Да"'
        },
        {
            'question': 'Какой логический оператор означает "оба"?',
            'options': ['and', 'or', 'not', 'both'],
            'correct': 0,
            'explanation': 'and - оба условия должны быть истинны'
        }
    ],
    'functions': [
        {
            'question': 'Как определить функцию?',
            'options': ['def функция():', 'function функция():', 'def: функция()', 'function: функция()'],
            'correct': 0,
            'explanation': 'Используйте ключевое слово def'
        },
        {
            'question': 'Что делает return?',
            'options': ['Возвращает результат', 'Выходит из программы', 'Перезагружает', 'Ничего'],
            'correct': 0,
            'explanation': 'return передаёт результат вызывающему коду'
        }
    ]
}
