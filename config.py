"""
Configuration file for Python Learning App
"""

# Application settings
APP_NAME = "Python Learning App"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Learning Team"

# UI Settings
DEFAULT_THEME = "light"
AVAILABLE_THEMES = ["light", "dark"]
DEFAULT_FONT_SIZE = 10
DEFAULT_FONT_FAMILY = "Courier New"

# Database settings
DB_FILE = "learning_progress.db"
DB_AUTO_BACKUP = True
DB_BACKUP_INTERVAL = 3600  # seconds

# Code execution settings
CODE_TIMEOUT = 5  # seconds
MAX_OUTPUT_LINES = 1000
SAFE_BUILTINS = {
    'print', 'len', 'range', 'str', 'int', 'float', 'bool', 'list',
    'dict', 'tuple', 'set', 'sum', 'max', 'min', 'sorted', 'reversed',
    'enumerate', 'zip', 'map', 'filter', 'isinstance', 'type'
}

# Content settings
LESSONS_PER_PAGE = 5
EXERCISES_PER_LEVEL = 10

# Achievement settings
ACHIEVEMENTS = {
    'first_lesson': {
        'name': '🌟 First Step',
        'description': 'Complete your first lesson',
        'icon': '🌟'
    },
    'five_lessons': {
        'name': '🎓 Student',
        'description': 'Complete 5 lessons',
        'icon': '🎓'
    },
    'ten_lessons': {
        'name': '📚 Scholar',
        'description': 'Complete 10 lessons',
        'icon': '📚'
    },
    'master_syntax': {
        'name': '💪 Syntax Master',
        'description': 'Master basic syntax module',
        'icon': '💪'
    },
    'function_wizard': {
        'name': '🧙 Function Wizard',
        'description': 'Complete all function exercises',
        'icon': '🧙'
    },
    'oop_expert': {
        'name': '🏆 OOP Expert',
        'description': 'Complete all OOP lessons',
        'icon': '🏆'
    },
    'perfect_score': {
        'name': '⭐ Perfect Score',
        'description': 'Get 100% on an exercise',
        'icon': '⭐'
    },
    'code_explorer': {
        'name': '🔍 Code Explorer',
        'description': 'Run 100 code snippets',
        'icon': '🔍'
    }
}

# Resource links
RESOURCE_LINKS = {
    'Python Docs': 'https://docs.python.org/3/',
    'Real Python': 'https://realpython.com/',
    'GeeksforGeeks': 'https://www.geeksforgeeks.org/python-programming-language/',
    'Stack Overflow': 'https://stackoverflow.com/questions/tagged/python',
    'PEP 8 Guide': 'https://www.python.org/dev/peps/pep-0008/',
}

# Difficulty levels
DIFFICULTY_LEVELS = {
    'easy': {'color': '#4CAF50', 'points': 10},
    'medium': {'color': '#FF9800', 'points': 25},
    'hard': {'color': '#F44336', 'points': 50}
}

# UI Colors
COLORS = {
    'primary': '#007acc',
    'success': '#4CAF50',
    'warning': '#FF9800',
    'danger': '#F44336',
    'info': '#2196F3',
    'light': '#f5f5f5',
    'dark': '#1e1e1e'
}
