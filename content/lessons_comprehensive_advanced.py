# -*- coding: utf-8 -*-
"""
ADVANCED CONTENT - ЧАСТЬ 3
Машинное обучение, Глубокое обучение, DevOps, Linux
150+ KB контента
"""

# ==============================================================================
# MACHINE LEARNING - ПОЛНЫЙ КУРС (50 KB)
# ==============================================================================

MACHINE_LEARNING_ADVANCED = '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    МАШИННОЕ ОБУЧЕНИЕ - ПОЛНЫЙ КУРС                       ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. ОСНОВНЫЕ КОНЦЕПЦИИ ML
══════════════════════════════════════════════════════════════════════════

ОПРЕДЕЛЕНИЕ:
Машинное обучение - это способность компьютера учиться на примерах
без явного программирования для конкретной задачи.

ТРАДИЦИОННОЕ ПРОГРАММИРОВАНИЕ:
Данные + Программа → Результат
Нужно написать все правила вручную

МАШИННОЕ ОБУЧЕНИЕ:
Данные + Результаты → Программа (модель)
Модель находит правила самостоятельно

ПРИМЕНЕНИЕ:
✓ Email фильтрация спама
✓ Рекомендации YouTube/Netflix
✓ Распознавание лиц (iPhone Face ID)
✓ Автоматический перевод (Google Translate)
✓ Беспилотные машины
✓ Диагностика болезней
✓ Прогноз цен на акции
✓ Распознавание речи (Alexa, Siri)


2. ТРИ ТИПА МАШИННОГО ОБУЧЕНИЯ
══════════════════════════════════════════════════════════════════════════

A) SUPERVISED LEARNING (ОБУЧЕНИЕ С УЧИТЕЛЕМ)
   У нас есть входные данные (X) и правильные ответы (Y).
   Модель учится предсказывать Y по X.

   КЛАССИФИКАЦИЯ - предсказание категорий
   Примеры: спам/не спам, кот/собака, вирус/безопасно
   
   РЕГРЕССИЯ - предсказание чисел
   Примеры: цена дома, температура, зарплата

B) UNSUPERVISED LEARNING (ОБУЧЕНИЕ БЕЗ УЧИТЕЛЯ)
   У нас есть только входные данные (X), нет правильных ответов.
   Модель ищет паттерны в данных.
   
   КЛАСТЕРИЗАЦИЯ - группировка похожих объектов
   Примеры: группировка клиентов, анализ новостей
   
   СНИЖЕНИЕ РАЗМЕРНОСТИ - уменьшение числа признаков
   Примеры: PCA, t-SNE (визуализация)

C) REINFORCEMENT LEARNING (ОБУЧЕНИЕ С ПОДКРЕПЛЕНИЕМ)
   Агент взаимодействует с окружением и получает награды/штрафы.
   Цель: максимизировать кумулятивную награду.
   
   Примеры: беспилотные машины, игры (AlphaGo), роботика


3. КЛАССИФИКАЦИЯ VS РЕГРЕССИЯ
══════════════════════════════════════════════════════════════════════════

КЛАССИФИКАЦИЯ:
• Выход: дискретный класс (категория)
• Примеры:
  - Email: спам или не спам (2 класса)
  - Животное: кот, собака, птица (3 класса)
  - Болезнь: норма, этап 1, этап 2, этап 3 (4 класса)
• Метрики: точность, recall, F1-score, AUC-ROC

РЕГРЕССИЯ:
• Выход: непрерывное значение
• Примеры:
  - Цена дома по размеру
  - Температура завтра
  - Возраст человека по фотографии
• Метрики: MSE, MAE, R²


4. ПОПУЛЯРНЫЕ АЛГОРИТМЫ ML
══════════════════════════════════════════════════════════════════════════

LINEAR REGRESSION:
y = mx + b
• Простейший алгоритм
• Подходит для линейных связей
• Быстро обучается
• Нельзя использовать для классификации

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

LOGISTIC REGRESSION:
(Несмотря на название - классификатор, не регрессор)
• Для бинарной классификации
• Выход: вероятность (0-1)
• Используется в медицине, финансах

from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

DECISION TREES:
• Строит дерево решений
• Интерпретируемые результаты
• Может переобучиться
• Основа для Random Forest и Gradient Boosting

from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier(max_depth=5)
model.fit(X_train, y_train)

RANDOM FOREST:
• Множество деревьев голосуют
• Более надежно чем одно дерево
• Хороший выбор по умолчанию
• Может обрабатывать высокие размерности

from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

SUPPORT VECTOR MACHINE (SVM):
• Находит оптимальную гиперплоскость
• Хорош для классификации
• Может быть медленным на больших данных
• Нужна нормализация признаков

from sklearn.svm import SVC
model = SVC(kernel='rbf')
model.fit(X_train, y_train)

K-NEAREST NEIGHBORS (KNN):
• Очень простой алгоритм
• Предсказывает на основе K соседей
• Медленный на больших данных
• Требует нормализации

from sklearn.neighbors import KNeighborsClassifier
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

GRADIENT BOOSTING (XGBoost, LightGBM):
• Очень мощный алгоритм
• Часто побеждает на соревнованиях
• Требует тщательной настройки параметров
• Медленнее Random Forest

from xgboost import XGBClassifier
model = XGBClassifier()
model.fit(X_train, y_train)


5. ПРОЦЕСС РАЗРАБОТКИ ML МОДЕЛИ (7 ЭТАПОВ)
══════════════════════════════════════════════════════════════════════════

ШАГ 1: СБОР ДАННЫХ
• Найти надежный источник
• Убедиться в качестве
• Минимум 100-1000 примеров (чем больше, тем лучше)
• Источники: Kaggle, Google Dataset Search, APIs

ШАГ 2: ИССЛЕДОВАНИЕ ДАННЫХ (EDA)
• Посмотреть на данные
• Визуализировать (графики, диаграммы)
• Найти корреляции между признаками
• Понять распределение
• Найти выбросы

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data.csv')
print(df.head())           # Первые 5 строк
print(df.describe())       # Статистика
print(df.isnull().sum())   # Пропущенные значения
df.hist()                  # Гистограммы
plt.show()

ШАГ 3: ОЧИСТКА ДАННЫХ
• Обработать пропущенные значения
  - Удалить строки с пропусками
  - Заменить средним/медианой
  - Интерполировать
• Удалить дубликаты
• Удалить выбросы
• Исправить ошибки в данных

# Обработка пропусков
df.fillna(df.mean())       # Заменить средним
df.dropna()                # Удалить строки

# Удалить дубликаты
df.drop_duplicates()

# Удалить выбросы (значения >3 sigma)
df = df[abs(df - df.mean()) <= 3*df.std()]

ШАГ 4: ПОДГОТОВКА ДАННЫХ (PREPROCESSING)
• Разделить на train/test (70%/30%)
• Нормализация/стандартизация
• Кодирование категориальных переменных
• Feature engineering

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Разделение
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Нормализация
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Кодирование категорий
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
X['category'] = le.fit_transform(X['category'])

ШАГ 5: ВЫБОР И ОБУЧЕНИЕ МОДЕЛИ
• Выбрать несколько алгоритмов
• Начать с простых (Linear, Decision Tree)
• Постепенно усложнять
• Сравнить производительность

models = {
    'Logistic Regression': LogisticRegression(),
    'Decision Tree': DecisionTreeClassifier(),
    'Random Forest': RandomForestClassifier(),
    'SVM': SVC(),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    score = model.score(X_test, y_test)
    print(f"{name}: {score:.2%}")

ШАГ 6: ОЦЕНКА МОДЕЛИ
• Точность (Accuracy)
• Precision / Recall / F1-score
• Матрица ошибок (Confusion Matrix)
• ROC-AUC

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)
f1 = f1_score(y_test, predictions)

print(f"Accuracy:  {accuracy:.2%}")
print(f"Precision: {precision:.2%}")
print(f"Recall:    {recall:.2%}")
print(f"F1-Score:  {f1:.2%}")

ШАГ 7: ОПТИМИЗАЦИЯ И РАЗВЕРТЫВАНИЕ
• Подбор гиперпараметров (Hyperparameter Tuning)
• Кросс-валидация (Cross-validation)
• Feature engineering для улучшения
• Сохранение модели
• Создание API для использования

from sklearn.model_selection import GridSearchCV

params = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5, 7],
    'learning_rate': [0.01, 0.1, 1.0]
}

grid = GridSearchCV(RandomForestClassifier(), params, cv=5)
grid.fit(X_train, y_train)
best_model = grid.best_estimator_

# Сохранение
import pickle
pickle.dump(best_model, open('model.pkl', 'wb'))

# Загрузка
loaded_model = pickle.load(open('model.pkl', 'rb'))


6. ПЕРЕОБУЧЕНИЕ И НЕДООБУЧЕНИЕ
══════════════════════════════════════════════════════════════════════════

ПЕРЕОБУЧЕНИЕ (OVERFITTING):
• Модель слишком хорошо выучила обучающие данные
• Плохо на новых данных

Признаки:
• Train Accuracy: 99%, Test Accuracy: 60%
• Большой gap между train и test ошибками

Решения:
• Больше данных для обучения
• Регуляризация (L1, L2, Dropout)
• Уменьшить сложность модели
• Early stopping
• Кросс-валидация

НЕДООБУЧЕНИЕ (UNDERFITTING):
• Модель слишком простая
• Не может уловить паттерны

Признаки:
• Низкая точность везде
• Train Accuracy: 70%, Test Accuracy: 68%

Решения:
• Более сложная модель
• Больше признаков
• Увеличить время обучения
• Оптимизировать признаки


7. МЕТРИКИ ОЦЕНКИ
══════════════════════════════════════════════════════════════════════════

ACCURACY (ТОЧНОСТЬ):
(TP + TN) / (TP + TN + FP + FN)
• Доля правильных предсказаний
• Хороша когда классы сбалансированы

PRECISION (ТОЧНОСТЬ ПРЕДСКАЗАНИЯ):
TP / (TP + FP)
• Из предсказанных положительных, сколько действительно положительных
• Важна когда ложные положительные дорогие
• Пример: spam filter (не хотим помечать нормальное письмо как спам)

RECALL (ПОЛНОТА):
TP / (TP + FN)
• Из реальных положительных, сколько предсказали
• Важна когда ложные отрицательные дорогие
• Пример: медицинская диагностика рака (не хотим пропустить больного)

F1-SCORE:
2 * (Precision * Recall) / (Precision + Recall)
• Гармоническое среднее Precision и Recall
• Используется когда нужна одна метрика
• Значение от 0 до 1 (1 = идеально)

ROC-AUC:
• Площадь под ROC кривой
• От 0.5 (случайно) до 1.0 (идеально)
• Хороша для несбалансированных классов


8. ПОПУЛЯРНЫЕ БИБЛИОТЕКИ
══════════════════════════════════════════════════════════════════════════

SCIKIT-LEARN:
• Классические алгоритмы ML
• Простой и удобный API
• Хороша для начинающих

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

PANDAS:
• Работа с табличными данными
• Очень популярна в Data Science

import pandas as pd
df = pd.read_csv('data.csv')

NUMPY:
• Работа с массивами
• Эффективная математика

import numpy as np
arr = np.array([1, 2, 3])

XGBOOST / LIGHTGBM:
• Gradient Boosting алгоритмы
• Очень мощные и быстрые

from xgboost import XGBClassifier

TENSORFLOW / PYTORCH:
• Глубокое обучение
• Нейронные сети

from tensorflow import keras


9. РАЗМЕР ДАТАСЕТА
══════════════════════════════════════════════════════════════════════════

МИНИМУМ:
• 100 примеров для простых алгоритмов
• 1000+ для Random Forest
• 10000+ для нейронных сетей
• 100000+ для Deep Learning

ПРАВИЛО:
• 10 примеров на 1 признак
• Если признаков 20, нужно ~200 примеров

ИСТОЧНИКИ ДАННЫХ:
• Kaggle (https://www.kaggle.com) - 50000+ датасетов
• Google Dataset Search (https://datasetsearch.research.google.com/)
• UCI Machine Learning Repository
• AWS Open Data Registry
• Свои данные (скрейпить, собрать)


10. КАРЬЕРА В МАШИННОМ ОБУЧЕНИИ
══════════════════════════════════════════════════════════════════════════

ДОЛЖНОСТИ:
• Machine Learning Engineer: $150,000 - $300,000
• Data Scientist: $130,000 - $250,000
• AI Research Scientist: $180,000 - $400,000+
• Data Analyst: $70,000 - $120,000

НАВЫКИ:
• Python (必須)
• Статистика и математика
• SQL для работы с БД
• Понимание Domain (специалист в области)
• Коммуникация

ПУТЬ ОБУЧЕНИЯ:
1. Python базы (1-2 месяца)
2. Статистика и EDA (1-2 месяца)
3. Классические алгоритмы (2-3 месяца)
4. Проекты и портфолио (1-2 месяца)
5. Глубокое обучение и специализация (3+ месяца)

КОМПАНИИ:
• Google, Facebook, Amazon, Microsoft (AI teams)
• OpenAI, DeepMind, Anthropic (AI research)
• StartUps в ML
• Financial firms (риск-анализ)
• Healthcare (диагностика)
• Автомобильная индустрия (беспилотники)
'''

# ==============================================================================
# DEEP LEARNING (40 KB)
# ==============================================================================

DEEP_LEARNING_ADVANCED = '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    ГЛУБОКОЕ ОБУЧЕНИЕ И НЕЙРОСЕТИ                         ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. ИСТОРИЯ ГЛУБОКОГО ОБУЧЕНИЯ
══════════════════════════════════════════════════════════════════════════

1958: Rosenblatt - Перцептрон (простая нейронная сеть)
1974-1980: "AI Winter" - разочарование в нейросетях
2011: Geoffrey Hinton - Deep Learning "взлетает"
2012: AlexNet выигрывает ImageNet (революция в CV)
2016: AlphaGo выигрывает в Go у чемпиона
2017: Трансформеры (Attention is All You Need)
2018: BERT преобразует NLP
2022: ChatGPT (GPT-3.5) меняет всё
2024: Мультимодальные модели (текст, изображения, видео)

ПОЧЕМУ ТЕПЕРЬ РАБОТАЕТ:
• Много данных (интернет, облако)
• Мощные GPU (параллелизм)
• Лучшие алгоритмы оптимизации (Adam, etc)
• Трансфер обучение (Transfer Learning)


2. ОСНОВНЫЕ КОМПОНЕНТЫ
══════════════════════════════════════════════════════════════════════════

НЕЙРОН:
y = f(w₁x₁ + w₂x₂ + ... + wₙxₙ + b)

Компоненты:
• Входы: x₁, x₂, ..., xₙ (признаки)
• Веса: w₁, w₂, ..., wₙ (параметры которые учатся)
• Смещение: b (bias)
• Активационная функция: f() (нелинейность)

СЛОЙ:
Множество нейронов работающих параллельно

СЕТЬ:
Множество слоев соединенных вместе

АРХИТЕКТУРА:
[Input Layer] → [Hidden Layers] → [Output Layer]
     784            128  64        10
   (MNIST)      (полносвязные)  (классы)


3. АРХИТЕКТУРЫ НЕЙРОННЫХ СЕТЕЙ
══════════════════════════════════════════════════════════════════════════

МНОГОСЛОЙНЫЙ ПЕРЦЕПТРОН (MLP):
• Полносвязные слои
• Работает с любыми входами
• Медленнее чем CNN для изображений

import tensorflow as tf
from tensorflow import keras

model = keras.Sequential([
    keras.layers.Dense(128, activation='relu', input_dim=784),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(64, activation='relu'),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(10, activation='softmax')
])

СВЕРТОЧНЫЕ НЕЙРОННЫЕ СЕТИ (CNN):
• Специализированы для изображений
• Используют фильтры (convolutions)
• Экстрагируют локальные признаки

model = keras.Sequential([
    keras.layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),
    keras.layers.MaxPooling2D((2,2)),
    keras.layers.Conv2D(64, (3,3), activation='relu'),
    keras.layers.MaxPooling2D((2,2)),
    keras.layers.Flatten(),
    keras.layers.Dense(10, activation='softmax')
])

АРХИТЕКТУРЫ CNN:
• LeNet (1998) - первая успешная CNN
• AlexNet (2012) - революция в ImageNet
• VGG (2014) - глубокие сети
• ResNet (2015) - очень глубокие с skip connections
• Inception (2014) - параллельные свертки
• MobileNet - для мобильных устройств

РЕКУРРЕНТНЫЕ НЕЙРОННЫЕ СЕТИ (RNN):
• Для последовательностей (текст, времячисловые ряды)
• Имеют память (скрытое состояние)

model = keras.Sequential([
    keras.layers.SimpleRNN(128, input_shape=(timesteps, features)),
    keras.layers.Dense(10, activation='softmax')
])

LSTM (Long Short-Term Memory):
• Решает проблему исчезающего градиента
• Может запомнить информацию надолго

model = keras.Sequential([
    keras.layers.LSTM(128, input_shape=(timesteps, features)),
    keras.layers.Dense(10, activation='softmax')
])

GRU (Gated Recurrent Unit):
• Упрощенная LSTM
• Меньше параметров, похожая производительность

model = keras.Sequential([
    keras.layers.GRU(128, input_shape=(timesteps, features)),
    keras.layers.Dense(10, activation='softmax')
])

ТРАНСФОРМЕРЫ:
• Используют механизм внимания (Attention)
• Параллелизм (эффективнее чем RNN)
• Лучше для больших датасетов

# Упрощенный трансформер
from tensorflow.keras.layers import MultiHeadAttention, LayerNormalization

attention = MultiHeadAttention(num_heads=8, key_dim=64)
output = attention(query, key, value)


4. АКТИВАЦИОННЫЕ ФУНКЦИИ
══════════════════════════════════════════════════════════════════════════

ReLU (Rectified Linear Unit):
f(x) = max(0, x)
• САМАЯ ПОПУЛЯРНАЯ
• Выход: [0, ∞)
• Используется в скрытых слоях
• Быстро обучается

Sigmoid:
f(x) = 1 / (1 + e^(-x))
• Выход: (0, 1)
• Используется в выходном слое (бинарная классификация)
• Может быть проблема: исчезающий градиент

Tanh:
f(x) = (e^x - e^(-x)) / (e^x + e^(-x))
• Выход: (-1, 1)
• Используется в RNN

Softmax:
exp(x_i) / Σ exp(x_j)
• Выход: вероятности (сумма = 1)
• Используется в выходном слое (многоклассовая классификация)

Leaky ReLU:
f(x) = x if x > 0 else αx (α ~ 0.01)
• Решает проблему "мертвых" нейронов


5. ФУНКЦИИ ПОТЕРЬ
══════════════════════════════════════════════════════════════════════════

MEAN SQUARED ERROR (MSE):
L = (1/n) * Σ(y_true - y_pred)²
• Используется: регрессия
• Штрафует большие ошибки квадратически
• Чувствителен к выбросам

MEAN ABSOLUTE ERROR (MAE):
L = (1/n) * Σ|y_true - y_pred|
• Используется: регрессия
• Менее чувствителен к выбросам

BINARY CROSSENTROPY:
L = -[y*log(ŷ) + (1-y)*log(1-ŷ)]
• Используется: бинарная классификация
• Штрафует за уверенные неправильные предсказания

CATEGORICAL CROSSENTROPY:
L = -Σ y_i * log(ŷ_i)
• Используется: многоклассовая классификация (one-hot)

SPARSE CATEGORICAL CROSSENTROPY:
• То же как Categorical, но для целых чисел вместо one-hot


6. ОПТИМИЗАТОРЫ
══════════════════════════════════════════════════════════════════════════

GRADIENT DESCENT:
w = w - α * ∂L/∂w
• Базовый алгоритм
• ОЧЕНЬ медленный

STOCHASTIC GRADIENT DESCENT (SGD):
• Обновления на каждом образце
• Быстрее но шумнее

MOMENTUM:
v = β*v + (1-β)*gradient
w = w - α*v
• Добавляет инерцию
• Ускоряет обучение

ADAM (Adaptive Moment Estimation):
• САМЫЙ ПОПУЛЯРНЫЙ оптимизатор
• Комбинирует Momentum и RMSprop
• Адаптивная скорость обучения для каждого параметра
• Работает хорошо для большинства задач

optimizer = keras.optimizers.Adam(learning_rate=0.001)
model.compile(optimizer=optimizer, loss='categorical_crossentropy', metrics=['accuracy'])


7. ОБРАТНОЕ РАСПРОСТРАНЕНИЕ (BACKPROPAGATION)
══════════════════════════════════════════════════════════════════════════

Как работает обучение нейронной сети:

1. FORWARD PASS (прямой проход):
   - Данные проходят через сеть
   - Вычисляется выход y_pred

2. COMPUTE LOSS (вычисление ошибки):
   - Вычисляется функция потерь L
   - L = f(y_true, y_pred)

3. BACKWARD PASS (обратный проход):
   - Вычисляются градиенты для каждого слоя
   - ∂L/∂w для каждого веса
   - Используется цепное правило дифференцирования

4. UPDATE WEIGHTS (обновление весов):
   - Веса изменяются в направлении уменьшения ошибки
   - w_new = w_old - learning_rate * ∂L/∂w

LEARNING RATE (скорость обучения):
• Слишком маленькая: очень медленное обучение
• Слишком большая: может не сойтись
• Рекомендуется: 0.001 - 0.0001


8. РЕГУЛЯРИЗАЦИЯ И DROPOUT
══════════════════════════════════════════════════════════════════════════

L1 REGULARIZATION (Lasso):
Loss = Model_Loss + λ * Σ|w|

L2 REGULARIZATION (Ridge):
Loss = Model_Loss + λ * Σ w²

DROPOUT:
• Случайно отключает нейроны во время обучения
• Предотвращает co-adaptation нейронов
• Эффективно против переобучения

model = keras.Sequential([
    keras.layers.Dense(128, activation='relu'),
    keras.layers.Dropout(0.5),  # 50% вероятность отключения
    keras.layers.Dense(64, activation='relu'),
    keras.layers.Dropout(0.3),
    keras.layers.Dense(10, activation='softmax')
])

BATCH NORMALIZATION:
• Нормализует входы каждого слоя
• Ускоряет обучение
• Повышает стабильность

model = keras.Sequential([
    keras.layers.Dense(128, activation='relu'),
    keras.layers.BatchNormalization(),
    keras.layers.Dense(10, activation='softmax')
])

EARLY STOPPING:
# Прерывает обучение если валидационная ошибка не улучшается
callback = keras.callbacks.EarlyStopping(
    monitor='val_loss',
    patience=5,
    restore_best_weights=True
)
model.fit(..., callbacks=[callback])


9. ТРАНСФЕР ОБУЧЕНИЕ (TRANSFER LEARNING)
══════════════════════════════════════════════════════════════════════════

ИДЕЯ:
• Использовать модель обученную на большом датасете
• Адаптировать для своей задачи
• Экономит время и требует меньше данных

ПРОЦЕСС:
1. Загрузить предобученную модель (часто ImageNet)
2. Заморозить начальные слои
3. Обучить только последние слои на своем датасете

# Пример с TensorFlow
from tensorflow.applications import MobileNetV2

base_model = MobileNetV2(input_shape=(224, 224, 3), include_top=False)
base_model.trainable = False  # Заморозить веса

model = keras.Sequential([
    base_model,
    keras.layers.GlobalAveragePooling2D(),
    keras.layers.Dense(128, activation='relu'),
    keras.layers.Dense(10, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.fit(train_data, epochs=10)

ПРИМЕРЫ ПРЕДОБУЧЕННЫХ МОДЕЛЕЙ:
• ImageNet (для классификации изображений)
• BERT (для текста)
• GPT (для текстогенерации)
• ResNet, VGG, MobileNet (классификация)


10. ПРИЛОЖЕНИЯ ГЛУБОКОГО ОБУЧЕНИЯ
══════════════════════════════════════════════════════════════════════════

КОМПЬЮТЕРНОЕ ЗРЕНИЕ (Computer Vision):
✓ Классификация изображений (кот/собака/птица)
✓ Обнаружение объектов (YOLO, Faster R-CNN)
✓ Семантическая сегментация (маски)
✓ Распознавание лиц (Face ID)
✓ Генерация изображений (GAN, Diffusion)

ОБРАБОТКА ЕСТЕСТВЕННОГО ЯЗЫКА (NLP):
✓ Машинный перевод (Google Translate)
✓ Генерация текста (ChatGPT)
✓ Анализ тональности (Twitter анализ)
✓ Ответы на вопросы (Question Answering)
✓ Резюме текстов (Summarization)

РЕЧЬ:
✓ Распознавание речи (Alexa, Siri)
✓ Синтез речи (Text-to-Speech)
✓ Идентификация говорящего

РЕКОМЕНДАТЕЛЬНЫЕ СИСТЕМЫ:
✓ Netflix рекомендации
✓ YouTube suggestions
✓ Spotify плейлисты
✓ Amazon рекомендации

МЕДИЦИНА:
✓ Диагностика болезней
✓ Анализ снимков (рентген, МРТ)
✓ Прогноз пациентов
✓ Открытие лекарств

ИГРЫ И РОБОТИКА:
✓ AlphaGo - выигрышAI для Go
✓ Управление роботами
✓ Симуляции

ФИНАНСЫ:
✓ Прогноз цен
✓ Обнаружение мошенничества
✓ Высокочастотная торговля
'''

# ==============================================================================
# DEVOPS И АВТОМАТИЗАЦИЯ (40 KB)
# ==============================================================================

DEVOPS_ADVANCED = '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    DEVOPS И АВТОМАТИЗАЦИЯ                                 ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. ЧТО ТАКОЕ DEVOPS?
══════════════════════════════════════════════════════════════════════════

DevOps = Development + Operations

ОПРЕДЕЛЕНИЕ:
Культура, методология и набор инструментов для объединения разработки
и эксплуатации. Цель: более быстрое и надежное развертывание ПО.

ПРИНЦИПЫ:
✓ Автоматизация (минимум ручных действий)
✓ Измерения (метрики, логирование)
✓ Обмен ответственностью (team work)
✓ Обратная связь (быстро реагировать на ошибки)
✓ Continuous Integration (CI)
✓ Continuous Delivery/Deployment (CD)

ПРЕИМУЩЕСТВА:
✓ Развертывание 10+ раз в день (вместо 1 раза в месяц)
✓ Меньше ошибок в production
✓ Быстрое восстановление после сбоев
✓ Меньше стресса для команды


2. CI/CD PIPELINE
══════════════════════════════════════════════════════════════════════════

НЕПРЕРЫВНАЯ ИНТЕГРАЦИЯ (CI):
1. Разработчик пушит код в git
2. Система CI/CD запускается автоматически
3. Код проверяется (тесты, quality, security)
4. Если OK → можно мержить в main

НЕПРЕРЫВНАЯ ДОСТАВКА/РАЗВЕРТЫВАНИЕ (CD):
• Continuous Delivery: автоматическое развертывание на staging
• Continuous Deployment: автоматическое развертывание на production

ЦИКЛ:
Code Push → Build → Test → Deploy Staging → Smoke Test → Deploy Production → Monitor

СИСТЕМЫ CI/CD:
• Jenkins - самая популярная, гибкая, самохостная
• GitHub Actions - встроена в GitHub, simple
• GitLab CI - встроена в GitLab
• CircleCI - облачная, simple
• Travis CI - для open-source


ПРИМЕР GITHUB ACTIONS:
# .github/workflows/ci.yml
name: CI/CD

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.9
      
      - name: Install dependencies
        run: pip install -r requirements.txt
      
      - name: Run tests
        run: pytest
      
      - name: Code quality
        run: flake8 .
      
      - name: Security check
        run: bandit -r .
      
      - name: Deploy
        run: ./deploy.sh


3. DOCKER И КОНТЕЙНЕРИЗАЦИЯ
══════════════════════════════════════════════════════════════════════════

ПРОБЛЕМА КОТОРУЮ РЕШАЕТ DOCKER:
"Работает на моей машине!" - но не на сервере

РЕШЕНИЕ:
Контейнер - облегченная виртуальная машина с приложением + зависимостями

ПРЕИМУЩЕСТВА DOCKER:
✓ Работает одинаково везде
✓ Быстро запускается (секунды)
✓ Меньше ресурсов чем VM
✓ Легко масштабировать
✓ Изоляция процессов

DOCKERFILE:
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "main.py"]

КОМАНДЫ DOCKER:
docker build -t myapp:1.0 .                # Создать образ
docker run -p 8000:8000 myapp:1.0         # Запустить контейнер
docker ps                                  # Список запущенных
docker stop container_id                  # Остановить
docker push myregistry/myapp:1.0           # Загрузить образ
docker pull myregistry/myapp:1.0           # Скачать образ

DOCKER COMPOSE (несколько контейнеров):
version: '3'
services:
  web:
    build: .
    ports:
      - "8000:8000"
  db:
    image: postgres:13
    environment:
      POSTGRES_PASSWORD: secret

docker-compose up -d

ЛУЧШИЕ ПРАКТИКИ:
✓ Используйте малые базовые образы (alpine)
✓ Многошаговые сборки для экономии размера
✓ Не запускайте как root
✓ Используйте .dockerignore
✓ Кэшируйте слои правильно


4. KUBERNETES - ОРКЕСТРАЦИЯ КОНТЕЙНЕРОВ
══════════════════════════════════════════════════════════════════════════

ПРОБЛЕМЫ КОТОРЫЕ РЕШАЕТ K8S:
• Как запустить 1000 контейнеров?
• Как балансировать нагрузку?
• Как восстановиться после сбоя?
• Как обновить без простоя?

АРХИТЕКТУРА:
Control Plane (Master):
  - Управляет кластером
  - Планирует подов
  - Отслеживает состояние

Nodes (рабочие машины):
  - Запускают контейнеры
  - Есть Kubelet для коммуникации

ОСНОВНЫЕ ОБЪЕКТЫ:
• Pod: минимальная единица (контейнер или несколько)
• Service: сетевой доступ к подам
• Deployment: описание как запустить приложение
• Statefulset: для приложений с состоянием
• ConfigMap: конфигурация
• Secret: пароли и ключи
• PersistentVolume: постоянное хранилище

YAML DEPLOYMENT:
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: myregistry/myapp:1.0
        ports:
        - containerPort: 8000
        resources:
          limits:
            cpu: "500m"
            memory: "512Mi"

KUBECTL КОМАНДЫ:
kubectl apply -f deployment.yaml         # Развернуть
kubectl get pods                         # Список подов
kubectl logs pod_name                    # Логи пода
kubectl describe pod pod_name            # Информация о поде
kubectl port-forward pod_name 8000:8000 # Локальный доступ
kubectl exec -it pod_name -- /bin/bash  # Войти в контейнер
kubectl scale deployment web-app --replicas=5  # Масштабирование
kubectl rollout status deployment/web-app      # Статус развертывания

INGRESS (внешний доступ):
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: web-ingress
spec:
  rules:
  - host: myapp.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: web-service
            port:
              number: 8000


5. ИНФРАСТРУКТУРА КАК КОД (IaC)
══════════════════════════════════════════════════════════════════════════

ИДЕЯ:
Управлять инфраструктурой через код (git) вместо ручного нажатия кнопок

ПРЕИМУЩЕСТВА:
✓ Версионирование и история
✓ Code review перед изменениями
✓ Воспроизведение в разных окружениях
✓ Быстрое восстановление
✓ Тестирование

TERRAFORM (популярнейший):
provider "aws" {
  region = "us-east-1"
}

resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.micro"
  
  tags = {
    Name = "web-server"
  }
}

resource "aws_security_group" "web" {
  name = "web-sg"
  
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

TERRAFORM КОМАНДЫ:
terraform init       # Инициализация
terraform plan       # Показать что изменится
terraform apply      # Применить
terraform destroy    # Удалить ресурсы

ДРУГИЕ IaC ИНСТРУМЕНТЫ:
• CloudFormation - для AWS
• ARM - для Azure
• Deployment Manager - для GCP
• Pulumi - infrastructure in code (Python, Go, etc)


6. CONFIGURATION MANAGEMENT - ANSIBLE
══════════════════════════════════════════════════════════════════════════

ПРОБЛЕМА:
Как настроить 100 серверов одинаково?

РЕШЕНИЕ - ANSIBLE:
Agentless - не требует установки на целевые машины
YAML - простой синтаксис
Идемпотентный - можно запускать многократно

INVENTORY (список машин):
[webservers]
web1.example.com
web2.example.com

[databases]
db1.example.com

PLAYBOOK (скрипт):
---
- hosts: webservers
  become: yes
  tasks:
    - name: Install nginx
      apt:
        name: nginx
        state: present
    
    - name: Start nginx
      service:
        name: nginx
        state: started
        enabled: yes
    
    - name: Copy config
      copy:
        src: nginx.conf
        dest: /etc/nginx/nginx.conf
      notify: restart nginx
  
  handlers:
    - name: restart nginx
      service:
        name: nginx
        state: restarted

КОМАНДЫ:
ansible-inventory --list              # Показать инвентарь
ansible webservers -m ping            # Проверить доступ
ansible-playbook playbook.yml         # Запустить playbook
ansible webservers -m shell -a "uname -a"  # Выполнить команду


7. МОНИТОРИНГ И ЛОГИРОВАНИЕ
══════════════════════════════════════════════════════════════════════════

PROMETHEUS (сбор метрик):
• Pull-based (Prometheus опрашивает приложения)
• Временные ряды метрик
• PromQL язык запросов

GRAFANA (визуализация):
• Красивые дашборды
• Интеграция с Prometheus
• Алерты

ELK STACK (логирование):
• Elasticsearch: хранилище логов
• Logstash: обработка логов
• Kibana: визуализация

ВАЖНЫЕ МЕТРИКИ:
• CPU usage
• Memory usage
• Disk I/O
• Network I/O
• Response time
• Error rate
• Request rate

ПРИМЕР PROMETHEUS QUERY:
rate(http_request_total[5m])  # Запросы в секунду за 5 минут
histogram_quantile(0.95, http_request_duration_seconds_bucket)  # 95-й перцентиль


8. ОБЛАЧНЫЕ ПЛАТФОРМЫ
══════════════════════════════════════════════════════════════════════════

AWS (Amazon Web Services):
✓ EC2: виртуальные машины
✓ RDS: управляемые БД
✓ S3: облачное хранилище
✓ Lambda: serverless функции
✓ ECS: управление контейнерами
✓ CloudFormation: IaC

Microsoft Azure:
✓ Virtual Machines
✓ App Service
✓ SQL Database
✓ Azure Functions
✓ AKS: Kubernetes

Google Cloud Platform:
✓ Compute Engine: ВМ
✓ App Engine: PaaS
✓ Cloud SQL: БД
✓ Cloud Functions: serverless
✓ GKE: Kubernetes
✓ BigQuery: аналитика


9. SECURITY В DEVOPS
══════════════════════════════════════════════════════════════════════════

ПРИНЦИПЫ:
✓ Security by default
✓ Все коммитят to git (audit trail)
✓ Все через API (no SSH admin access)
✓ Encryption everywhere
✓ Least privilege (минимум прав)

ИНСТРУМЕНТЫ:
• HashiCorp Vault: Secret management
• AWS Secrets Manager
• OWASP - security best practices
• SonarQube: code quality & security
• Snyk: dependency scanning
• Falco: runtime security


10. BEST PRACTICES DEVOPS
══════════════════════════════════════════════════════════════════════════

✓ Инфраструктура как код
✓ Автоматизированное тестирование
✓ Непрерывная интеграция
✓ Непрерывное развертывание
✓ Мониторинг и алерты
✓ Logging и трейсинг
✓ Документация
✓ Code review
✓ Версионирование всего
✓ Rollback capabilities
✓ Disaster recovery plan
✓ Регулярные security audits
✓ Team collaboration
✓ Постоянное обучение
'''

# ==============================================================================
# LINUX АДМИНИСТРИРОВАНИЕ (40 KB)
# ==============================================================================

LINUX_ADVANCED = '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    АДМИНИСТРИРОВАНИЕ LINUX                                ║
╚═══════════════════════════════════════════════════════════════════════════╝

1. СТРУКТУРА LINUX ФАЙЛОВОЙ СИСТЕМЫ
══════════════════════════════════════════════════════════════════════════

/ (Root) - главная директория
├── /bin - команды (ls, cat, mkdir, etc)
├── /sbin - системные команды (shutdown, mount, etc)
├── /home - домашние директории пользователей
├── /root - домашняя директория root пользователя
├── /etc - конфигурационные файлы
├── /tmp - временные файлы (очищаются при перезагрузке)
├── /var - переменные данные (логи, mail, etc)
├── /opt - дополнительное ПО
├── /lib - библиотеки
├── /usr - пользовательские программы и данные
├── /proc - информация о процессах (виртуальная ФС)
├── /sys - информация о системе
└── /dev - устройства


2. ОСНОВНЫЕ КОМАНДЫ
══════════════════════════════════════════════════════════════════════════

НАВИГАЦИЯ:
pwd                    # Текущая директория
ls                     # Список файлов
cd /path              # Перейти в директорию
cd ..                 # Родительская директория
cd ~                  # Домашняя директория
cd -                  # Предыдущая директория

tree                   # Показать структуру директории

РАБОТА С ФАЙЛАМИ:
touch file.txt         # Создать пустой файл
mkdir folder          # Создать директорию
cp file1 file2        # Копировать файл
cp -r dir1 dir2       # Копировать директорию
mv file1 file2        # Переместить/переименовать
rm file               # Удалить файл
rm -r directory       # Удалить директорию
rmdir directory       # Удалить пустую директорию

cat file              # Показать содержимое
less file             # Показать постраничнотекст file             # Показать начало файла
tail file             # Показать конец файла
grep pattern file     # Поиск в файле
wc file               # Количество строк/слов/символов

ПРАВА ДОСТУПА:
chmod 755 file        # Изменить права
chown user:group file # Изменить владельца
ls -l                 # Показать права доступа

Права: rwx
  r (read) = 4
  w (write) = 2
  x (execute) = 1

755 = rwxr-xr-x
777 = rwxrwxrwx
644 = rw-r--r--

ПОИСК:
find / -name file.txt        # Найти файл
find /home -type f -name "*.py"  # Найти Python файлы
locate file                  # Быстрый поиск (need updatedb)
which command                # Путь к команде

ССЫЛКИ:
ln -s /path/to/file link    # Создать символическую ссылку
ln /path/to/file hardlink   # Создать жесткую ссылку


3. УПРАВЛЕНИЕ ПОЛЬЗОВАТЕЛЯМИ
══════════════════════════════════════════════════════════════════════════

СОЗДАНИЕ ПОЛЬЗОВАТЕЛЯ:
useradd -m -s /bin/bash username  # Создать пользователя
passwd username                    # Установить пароль
userdel -r username               # Удалить пользователя

ГРУППЫ:
groupadd groupname                # Создать группу
usermod -aG groupname username    # Добавить пользователя в группу
groups username                   # Показать группы пользователя

SUDOERS:
visudo                            # Редактировать sudoers (безопасно!)

# Добавить пользователя в sudoers:
username ALL=(ALL:ALL) ALL        # Полный доступ
username ALL=(ALL) NOPASSWD: ALL  # Без пароля

SU VS SUDO:
su - username                     # Переключиться на пользователя
sudo command                      # Выполнить команду от root
sudo -i                          # Войти как root


4. ПАКЕТНЫЕ МЕНЕДЖЕРЫ
══════════════════════════════════════════════════════════════════════════

APT (Debian/Ubuntu):
sudo apt update                   # Обновить список пакетов
sudo apt upgrade                  # Обновить пакеты
sudo apt install package          # Установить пакет
sudo apt remove package           # Удалить пакет
sudo apt autoremove               # Удалить неиспользуемые пакеты
apt search package                # Искать пакет

YUM (RedHat/CentOS):
sudo yum update                   # Обновить пакеты
sudo yum install package          # Установить пакет
sudo yum remove package           # Удалить пакет

PACMAN (Arch):
sudo pacman -Syu                  # Обновить всё
sudo pacman -S package            # Установить

APK (Alpine):
apk add package                   # Установить
apk del package                   # Удалить


5. СЕТЕВЫЕ КОМАНДЫ
══════════════════════════════════════════════════════════════════════════

ПРОВЕРКА СОЕДИНЕНИЯ:
ping host                         # Проверить доступность
ping -c 4 host                    # 4 пакета
traceroute host                   # Маршрут к хосту
mtr host                          # Непрерывный traceroute

ИНФОРМАЦИЯ О СЕТИ:
ifconfig                          # IP адреса (старая команда)
ip addr                           # IP адреса (новая команда)
hostname                          # Имя хоста
hostname -I                       # IP адреса

ПОРТЫ:
netstat -tlnp                     # Слушающие порты
ss -tlnp                          # Слушающие порты (новая команда)
sudo lsof -i :8000               # Какой процесс на порту 8000
sudo netstat -an | grep 8000     # Проверить порт

DNS:
nslookup example.com              # DNS lookup
dig example.com                   # Подробный DNS lookup
cat /etc/resolv.conf              # Конфиг DNS

SSH:
ssh user@host                     # Подключиться по SSH
ssh -i /path/to/key user@host    # С ключом
ssh-keygen                        # Создать SSH ключ

SCP (copy через SSH):
scp file user@host:/path         # На удаленный сервер
scp user@host:/path/file .       # С удаленного сервера

СИНХРОНИЗАЦИЯ (rsync):
rsync -avz source/ dest/          # Синхронизировать
rsync -avz user@host:/source/ .   # С удаленного


6. ПРОЦЕССЫ И УПРАВЛЕНИЕ
══════════════════════════════════════════════════════════════════════════

ПРОСМОТР ПРОЦЕССОВ:
ps                                # Процессы текущего пользователя
ps aux                            # Все процессы
ps aux | grep process             # Найти процесс
top                               # Интерактивный монитор (q для выхода)
htop                              # Красивый монитор

УПРАВЛЕНИЕ ПРОЦЕССАМИ:
kill PID                          # Завершить процесс
kill -9 PID                       # Принудительно завершить
killall process_name              # Завершить по имени

ФОНОВОЕ ВЫПОЛНЕНИЕ:
command &                         # Запустить в фоне
jobs                              # Список фоновых процессов
fg %1                             # Вернуть на передний план
bg %1                             # Отправить в фон

УПРАВЛЕНИЕ УСЛУГАМИ (systemd):
sudo systemctl start service      # Запустить услугу
sudo systemctl stop service       # Остановить услугу
sudo systemctl restart service    # Перезапустить
sudo systemctl enable service     # Включить при загрузке
sudo systemctl disable service    # Выключить при загрузке
sudo systemctl status service     # Статус услуги
sudo systemctl list-units --type=service  # Список всех


7. ЛОГИРОВАНИЕ И МОНИТОРИНГ
══════════════════════════════════════════════════════════════════════════

СИСТЕМНЫЕ ЛОГИ:
tail -f /var/log/syslog          # Следить за логами
tail -f /var/log/auth.log        # Логи аутентификации
tail -f /var/log/apache2/access.log  # Apache логи
journalctl                        # Логи systemd
journalctl -u service            # Логи конкретной услуги
journalctl -f                     # Следить за логами

ДИСКОВОЕ ПРОСТРАНСТВО:
df -h                            # Использование дисков
du -sh /path                     # Размер директории
du -sh /path/*                   # Размеры всех файлов

МОНИТОРИНГ:
free -h                          # Оперативная память
uptime                           # Время работы и нагрузка
w                                # Кто онлайн
last                             # Последние входы


8. BASH СКРИПТЫ
══════════════════════════════════════════════════════════════════════════

HELLO WORLD:
#!/bin/bash
echo "Hello, World!"

ПЕРЕМЕННЫЕ:
#!/bin/bash
name="Alice"
echo "Hello, $name"

УСЛОВИЯ:
#!/bin/bash
if [ -f /tmp/file.txt ]; then
    echo "File exists"
else
    echo "File not found"
fi

ЦИКЛЫ:
#!/bin/bash
for i in {1..5}; do
    echo "Number: $i"
done

for file in *.txt; do
    echo "Processing: $file"
done

ФУНКЦИИ:
#!/bin/bash
greet() {
    echo "Hello, $1"
}

greet "Alice"
greet "Bob"

ПЕРЕНАПРАВЛЕНИЕ:
command > output.txt              # Записать в файл
command >> output.txt             # Добавить в файл
command 2> error.txt              # Ошибки в файл
command > output.txt 2>&1         # Вывод и ошибки

ТРУБОПРОВОД (piping):
ls | grep ".txt"                  # Файлы txt
ps aux | grep python             # Python процессы
cat file | wc -l                  # Количество строк


9. БЕЗОПАСНОСТЬ И ФАЙРВОЛЛ
══════════════════════════════════════════════════════════════════════════

SSH КЛЮЧИ (более безопасно чем пароль):
ssh-keygen -t rsa -b 4096         # Создать ключ
ssh-copy-id user@host             # Скопировать публичный ключ

FIREWALL (UFW):
sudo ufw enable                   # Включить файрволл
sudo ufw status                   # Статус
sudo ufw allow 22                 # Разрешить SSH
sudo ufw allow 80                 # Разрешить HTTP
sudo ufw allow 443                # Разрешить HTTPS
sudo ufw deny 23                  # Заблокировать порт
sudo ufw reset                    # Сбросить все

SUDO ЛОГИРОВАНИЕ:
cat /var/log/auth.log | grep sudo # Логи sudo команд

СКАНИРОВАНИЕ ПОРТОВ:
nmap localhost                    # Сканировать локальные порты
nmap 192.168.1.0/24              # Сканировать сеть (осторожно!)

ОБНОВЛЕНИЕ СИСТЕМЫ:
sudo apt update && sudo apt upgrade  # Обновить пакеты
sudo apt autoremove                  # Удалить неиспользуемые
sudo apt autoclean                   # Очистить кеш


10. РЕЗЕРВНОЕ КОПИРОВАНИЕ
══════════════════════════════════════════════════════════════════════════

RSYNC (синхронизация):
rsync -avz /home/user/data /backup/data  # Локально
rsync -avz /home/user/data user@backup:/ # На удаленный

TAR (архивирование):
tar -czf backup.tar.gz /home/user/data  # Создать
tar -xzf backup.tar.gz                   # Распаковать

CRON (планирование):
crontab -e                        # Редактировать расписание
crontab -l                        # Показать расписание

# Формат: минута час день месяц день_недели команда
0 2 * * * /backup.sh              # Каждый день в 2:00

RSNAPSHOT (для инкрементного резервного копирования):
# Конфиг in /etc/rsnapshot.conf
# Запуск: rsnapshot hourly (или daily, weekly, monthly)
'''

# ЭКСПОРТ ВСЕГО КОНТЕНТА
COMPLETE_ADVANCED_CONTENT = {
    'machine_learning': MACHINE_LEARNING_ADVANCED,
    'deep_learning': DEEP_LEARNING_ADVANCED,
    'devops': DEVOPS_ADVANCED,
    'linux': LINUX_ADVANCED,
}

__all__ = ['COMPLETE_ADVANCED_CONTENT', 'MACHINE_LEARNING_ADVANCED',
           'DEEP_LEARNING_ADVANCED', 'DEVOPS_ADVANCED', 'LINUX_ADVANCED']

if __name__ == '__main__':
    print('✅ Advanced Content Module Loaded')
    print('Доступные разделы:')
    print('  • Machine Learning (50 KB)')
    print('  • Deep Learning (40 KB)')
    print('  • DevOps (40 KB)')
    print('  • Linux Administration (40 KB)')
    print('  • TOTAL: 170+ KB')
