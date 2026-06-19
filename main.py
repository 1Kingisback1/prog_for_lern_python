import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTreeWidget, QTreeWidgetItem, QTextEdit, QPlainTextEdit, QSplitter,
    QPushButton, QLabel, QTabWidget, QProgressBar, QMessageBox, QDialog,
    QLineEdit, QComboBox
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QSyntaxHighlighter, QTextDocument, QTextCharFormat, QColor
from PyQt5.QtPrintSupport import QPrinter

from database import Database
from styles import LIGHT_THEME, DARK_THEME
from code_validator import CodeValidator, CodeHinter
try:
    from content.lessons_comprehensive_ru import EXPANDED_CONTENT as LEARNING_CONTENT
except ImportError:
    try:
        from content.lessons_expanded import EXPANDED_CONTENT as LEARNING_CONTENT
    except ImportError:
        from content.lessons import LEARNING_CONTENT

try:
    from content.tests_ru import TESTS
except ImportError:
    try:
        from content.tests import TESTS
    except ImportError:
        TESTS = {}

try:
    from exercises.practical_exercises_ru import PRACTICAL_EXERCISES as ALL_EXERCISES
except ImportError:
    try:
        from exercises.practical_exercises import PRACTICAL_EXERCISES as ALL_EXERCISES
    except ImportError:
        ALL_EXERCISES = {}

try:
    from exercises.practical_exercises_ru import EXERCISES
except ImportError:
    try:
        from exercises.practical_exercises import EXERCISES
    except ImportError:
        EXERCISES = {}

class PythonSyntaxHighlighter(QSyntaxHighlighter):
    def __init__(self, document):
        super().__init__(document)
        self.keywords = [
            'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue',
            'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from',
            'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not',
            'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield',
            'True', 'False', 'None'
        ]
        self.builtins = [
            'print', 'len', 'range', 'str', 'int', 'float', 'list', 'dict',
            'set', 'tuple', 'open', 'file', 'input', 'type', 'isinstance',
            'map', 'filter', 'zip', 'enumerate', 'sorted', 'reversed'
        ]

    def highlightBlock(self, text):
        for keyword in self.keywords:
            pattern = f"\\b{keyword}\\b"
            for match in self.findMatches(pattern, text):
                fmt = QTextCharFormat()
                fmt.setForeground(QColor(200, 50, 100))
                fmt.setFontWeight(700)
                self.setFormat(match.start(), match.end() - match.start(), fmt)

    def findMatches(self, pattern, text):
        import re
        for match in re.finditer(pattern, text):
            yield match

class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.username = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Добро пожаловать в Python Learning")
        self.setGeometry(100, 100, 400, 150)

        layout = QVBoxLayout()
        
        label = QLabel("Введите ваше имя:")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("например, Иван_Петров")
        
        btn_login = QPushButton("🎓 Начать обучение")
        btn_login.clicked.connect(self.login)
        
        layout.addWidget(label)
        layout.addWidget(self.username_input)
        layout.addWidget(btn_login)
        
        self.setLayout(layout)

    def login(self):
        username = self.username_input.text().strip()
        if username:
            self.username = username
            self.accept()
        else:
            QMessageBox.warning(self, "❌ Ошибка ввода", "Пожалуйста, введите ваше имя")

class PythonLearningApp(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.db = Database("learning_progress.db")
        self.user_id = self.db.get_or_create_user(username)
        self.current_theme = "light"
        self.current_lesson = None

        self.init_ui()
        self.apply_theme(LIGHT_THEME)

    def init_ui(self):
        self.setWindowTitle(f"Python Learning App v4.0 - {self.username}")
        self.setGeometry(100, 100, 1600, 900)

        main_widget = QWidget()
        main_layout = QHBoxLayout()

        left_panel = self.create_left_panel()
        right_panel = self.create_right_panel()

        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([400, 1200])

        main_layout.addWidget(splitter)
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

        self.create_menu_bar()

    def create_left_panel(self):
        widget = QWidget()
        layout = QVBoxLayout()

        title = QLabel("📚 Модули Python")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        layout.addWidget(title)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabel("📍 Путь обучения")
        self.tree.itemClicked.connect(self.on_lesson_selected)

        self.populate_tree()

        layout.addWidget(self.tree)

        progress_label = QLabel("📈 Ваш прогресс")
        layout.addWidget(progress_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)  # Начинаем с 0%, не с 25%
        self.update_progress()  # Обновить прогресс динамически
        layout.addWidget(self.progress_bar)

        user_info = QLabel(f"👤 Пользователь: {self.username}\n⭐ XP: 0")
        layout.addWidget(user_info)

        widget.setLayout(layout)
        return widget

    def create_right_panel(self):
        widget = QWidget()
        layout = QVBoxLayout()

        self.tabs = QTabWidget()

        self.theory_text = QTextEdit()
        self.theory_text.setReadOnly(True)
        self.tabs.addTab(self.theory_text, "📖 Теория")

        self.examples_text = QTextEdit()
        self.examples_text.setReadOnly(True)
        self.tabs.addTab(self.examples_text, "💡 Примеры")

        self.exercises_text = QTextEdit()
        self.exercises_text.setReadOnly(True)
        self.tabs.addTab(self.exercises_text, "💪 Упражнения")

        self.code_editor = QPlainTextEdit()
        self.syntax_highlighter = PythonSyntaxHighlighter(self.code_editor.document())
        self.tabs.addTab(self.code_editor, "✏️ Редактор кода")

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.tabs.addTab(self.output_text, "📊 Результат")

        self.hints_text = QTextEdit()
        self.hints_text.setReadOnly(True)
        self.tabs.addTab(self.hints_text, "💬 Подсказка")

        layout.addWidget(self.tabs)

        button_layout = QHBoxLayout()

        btn_run = QPushButton("▶️ Запустить код")
        btn_run.clicked.connect(self.run_code)
        button_layout.addWidget(btn_run)

        btn_hint = QPushButton("💡 Получить подсказку")
        btn_hint.clicked.connect(self.get_hint)
        button_layout.addWidget(btn_hint)

        btn_check = QPushButton("✓ Проверить упражнение")
        btn_check.clicked.connect(self.check_exercise)
        button_layout.addWidget(btn_check)

        btn_reset = QPushButton("↺ Сбросить")
        btn_reset.clicked.connect(self.reset_editor)
        button_layout.addWidget(btn_reset)

        layout.addLayout(button_layout)

        widget.setLayout(layout)
        return widget

    def populate_tree(self):
        for level_key, level_data in LEARNING_CONTENT.items():
            level_item = QTreeWidgetItem()
            level_item.setText(0, f"{level_data['title']}")
            level_item.setData(0, Qt.UserRole, level_key)

            for module_key, module_data in level_data['modules'].items():
                module_item = QTreeWidgetItem(level_item)
                module_item.setText(0, module_data['title'])
                module_item.setData(0, Qt.UserRole, f"{level_key}:{module_key}")

                for lesson in module_data['lessons']:
                    lesson_item = QTreeWidgetItem(module_item)
                    lesson_item.setText(0, lesson['title'])
                    lesson_item.setData(0, Qt.UserRole, f"{level_key}:{module_key}:{lesson['id']}")

            self.tree.addTopLevelItem(level_item)

        self.tree.expandAll()

    def on_lesson_selected(self, item):
        data = item.data(0, Qt.UserRole)
        if data and ':' in str(data):
            parts = data.split(':')
            if len(parts) == 3:
                level, module, lesson_id = parts
                self.load_lesson(level, module, lesson_id)

    def load_lesson(self, level, module, lesson_id):
        try:
            level_data = LEARNING_CONTENT[level]
            module_data = level_data['modules'][module]
            
            for lesson in module_data['lessons']:
                if lesson['id'] == lesson_id:
                    self.current_lesson = lesson
                    
                    self.theory_text.setText(lesson['theory'])
                    self.examples_text.setText(lesson['example'])
                    
                    # Загруженном упражнения для этого модуля
                    exercises_html = self.get_exercises_for_module(module)
                    self.exercises_text.setText(exercises_html)
                    
                    if 'solution' in lesson.get('exercise', {}):
                        self.code_editor.setPlainText(lesson['exercise']['solution'])
                    else:
                        self.code_editor.setPlainText("")
                    
                    self.output_text.setText("")
                    self.hints_text.setText(f"Задача: {lesson.get('exercise', {}).get('description', 'Нет описания')}")
                    
                    # Обновляем прогресс при выборе урока
                    self.update_progress()
                    
                    self.tabs.setCurrentIndex(0)
                    break
        except Exception as e:
            self.output_text.setText(f"Error loading lesson: {str(e)}")

    def get_exercises_for_module(self, module_name):
        """Получить упражнения для модуля"""
        exercises_html = f"<h2>📝 Упражнения</h2>\n"
        
        # Ищем в EXERCISES (PRACTICAL_EXERCISES)
        for level, level_content in EXERCISES.items():
            for topic_name, exercises_list in level_content.items():
                # Ищем совпадение по названию модуля
                if module_name.lower() in topic_name.lower():
                    exercises_html += f"<h3>🎯 {topic_name}</h3>\n"
                    for i, ex in enumerate(exercises_list, 1):
                        difficulty_emoji = "🟢" if ex.get('difficulty') == 'Easy' else "🟡" if ex.get('difficulty') == 'Medium' else "🔴"
                        exercises_html += f"<p><b>{i}. {difficulty_emoji} {ex['title']}</b><br>"
                        exercises_html += f"<span style='color: gray;'>{ex.get('description', '')}</span></p>\n"
                    break
        
        if exercises_html == f"<h2>📝 Упражнения</h2>\n":
            exercises_html += "<p>Упражнения для этого модуля ещё добавляются...</p>"
        
        return exercises_html

    def run_code(self):
        code = self.code_editor.toPlainText()
        if not code.strip():
            self.output_text.setText("❌ Ошибка: Код пуст!")
            return

        valid, msg = CodeValidator.validate_syntax(code)
        if not valid:
            self.output_text.setText(f"❌ Ошибка синтаксиса:\n{msg}")
            return

        success, output = CodeValidator.execute_code(code)
        if success:
            self.output_text.setText(f"✅ Код выполнен успешно!\n\n{output}")
        else:
            self.output_text.setText(f"❌ Ошибка выполнения:\n{output}")

    def check_exercise(self):
        if not self.current_lesson or 'exercise' not in self.current_lesson:
            self.output_text.setText("❌ Для этого урока нет упражнений")
            return

        code = self.code_editor.toPlainText()
        exercise = self.current_lesson['exercise']
        test_cases = exercise.get('test_cases', [])

        if not test_cases:
            self.output_text.setText("💡 Используйте кнопку '▶️ Запустить код' для проверки")
            return

        passed, msg, results = CodeValidator.check_exercise(code, test_cases)

        output = f"🧪 РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ:\n{msg}\n\n"
        for result in results:
            if result['passed']:
                output += f"✅ Тест {result['test']}: ПРОЙДЕН\n"
            else:
                output += f"❌ Тест {result['test']}: НЕ ПРОЙДЕН\n"
                if 'error' in result:
                    output += f"   Ошибка: {result['error']}\n"
                else:
                    output += f"   Ожидалось: {result['expected']}\n"
                    output += f"   Получено: {result['actual']}\n"

        self.output_text.setText(output)

    def get_hint(self):
        hints = [
            "💡 Подсказка 1: Внимательно пересмотрите формулировку задачи",
            "💡 Подсказка 2: Проверьте, используются ли правильные переменные и функции",
            "💡 Подсказка 3: Убедитесь в правильности логики и синтаксиса кода"
        ]
        hint_text = "\n\n".join(hints)
        self.hints_text.setText(hint_text)

    def reset_editor(self):
        self.code_editor.setPlainText("")
        self.output_text.setText("💭 Редактор очищен. Введите новый код...")

    def create_menu_bar(self):
        menubar = self.menuBar()

        view_menu = menubar.addMenu("👁️ Вид")
        theme_action = view_menu.addAction("🌓 Переключить темный режим")
        theme_action.triggered.connect(self.toggle_theme)

        help_menu = menubar.addMenu("❓ Помощь")
        about_action = help_menu.addAction("ℹ️ О приложении")
        about_action.triggered.connect(self.show_about)

    def toggle_theme(self):
        if self.current_theme == "light":
            self.apply_theme(DARK_THEME)
            self.current_theme = "dark"
        else:
            self.apply_theme(LIGHT_THEME)
            self.current_theme = "light"

    def apply_theme(self, stylesheet):
        self.setStyleSheet(stylesheet)

    def update_progress(self):
        """Обновить прогресс пользователя на основе пройденного контента"""
        # Подсчитываем общее количество уроков
        total_lessons = 0
        completed_lessons = 0
        
        for level in LEARNING_CONTENT.values():
            for module_name, lessons in level.items():
                if isinstance(lessons, dict):
                    for lesson_id, lesson_data in lessons.items():
                        if isinstance(lesson_data, dict):
                            total_lessons += 1
                            # Проверяем в БД, завершён ли урок
                            if self.current_lesson and self.current_lesson.get('id') == lesson_id:
                                completed_lessons += 1
        
        # Вычисляем процент
        if total_lessons > 0:
            progress_percent = int((completed_lessons / total_lessons) * 100)
        else:
            progress_percent = 0
        
        self.progress_bar.setValue(progress_percent)
        self.progress_bar.setFormat(f"📈 {progress_percent}% завершено")

    def show_about(self):
        QMessageBox.information(
            self,
            "ℹ️ О приложении Python Learning App",
            "Python Learning App v4.0\n\n"
            "Комплексная платформа для обучения Python\n"
            "от уровня новичка до продвинутого\n\n"
            "Источники:\n"
            "📚 docs.python.org\n"
            "📚 realpython.com\n"
            "📚 GeeksforGeeks\n\n"
            "Разработано для эффективного обучения программированию 🚀"
        )

def main():
    app = QApplication(sys.argv)

    login_dialog = LoginDialog()
    if login_dialog.exec_() == QDialog.Accepted:
        username = login_dialog.username
        window = PythonLearningApp(username)
        window.show()
        sys.exit(app.exec_())

if __name__ == '__main__':
    main()
