LIGHT_THEME = """
    QMainWindow {
        background-color: #ffffff;
    }
    QWidget {
        background-color: #ffffff;
        color: #333333;
    }
    QSplitter::handle {
        background-color: #d0d0d0;
        width: 3px;
        margin: 2px 0px;
    }
    QTreeWidget {
        background-color: #f8f8f8;
        border: 1px solid #e8e8e8;
        border-radius: 12px;
        margin: 8px;
        padding: 12px;
    }
    QTreeWidget::item {
        padding: 6px 8px;
        border-radius: 6px;
        margin: 2px 0px;
    }
    QTreeWidget::item:selected {
        background-color: #0078d4;
        color: white;
        border-radius: 8px;
        padding: 6px 8px;
    }
    QTreeWidget::item:hover {
        background-color: #e8f0f8;
        border-radius: 6px;
    }
    QTextEdit, QPlainTextEdit {
        background-color: #ffffff;
        border: 1px solid #d0d0d0;
        border-radius: 8px;
        padding: 12px;
        font-family: 'Courier New', monospace;
        font-size: 10pt;
        margin: 6px;
    }
    QPushButton {
        background-color: #0078d4;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-weight: bold;
        margin: 5px;
        font-size: 10pt;
    }
    QPushButton:hover {
        background-color: #005a9e;
        border-radius: 8px;
    }
    QPushButton:pressed {
        background-color: #003d7a;
    }
    QLabel {
        color: #333333;
        padding: 6px;
        font-weight: normal;
    }
    QTabBar::tab {
        background-color: #e8e8e8;
        color: #333333;
        padding: 10px 18px;
        border: none;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
        margin-right: 2px;
        font-weight: 500;
    }
    QTabBar::tab:selected {
        background-color: #0078d4;
        color: white;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
    }
    QTabBar::tab:hover {
        background-color: #d0d0d0;
    }
    QProgressBar {
        border: 2px solid #d0d0d0;
        border-radius: 8px;
        background-color: #f0f0f0;
        padding: 3px;
        margin: 8px;
    }
    QProgressBar::chunk {
        background-color: #4CAF50;
        border-radius: 6px;
    }
    QLineEdit {
        border: 2px solid #d0d0d0;
        border-radius: 8px;
        padding: 10px;
        background-color: #ffffff;
        color: #333333;
        margin: 6px;
    }
    QLineEdit:focus {
        border: 2px solid #0078d4;
    }
    QComboBox {
        border: 2px solid #d0d0d0;
        border-radius: 8px;
        padding: 8px;
        background-color: #ffffff;
        color: #333333;
        margin: 6px;
    }
    QMessageBox {
        background-color: #ffffff;
    }
    QMessageBox QLabel {
        color: #333333;
    }
"""

DARK_THEME = """
    QMainWindow {
        background-color: #1e1e1e;
    }
    QWidget {
        background-color: #1e1e1e;
        color: #e0e0e0;
    }
    QSplitter::handle {
        background-color: #3e3e3e;
        width: 3px;
        margin: 2px 0px;
    }
    QTreeWidget {
        background-color: #252526;
        border: 1px solid #3e3e3e;
        border-radius: 12px;
        margin: 8px;
        padding: 12px;
        color: #e0e0e0;
    }
    QTreeWidget::item {
        padding: 6px 8px;
        border-radius: 6px;
        margin: 2px 0px;
        color: #e0e0e0;
    }
    QTreeWidget::item:selected {
        background-color: #0078d4;
        color: white;
        border-radius: 8px;
        padding: 6px 8px;
    }
    QTreeWidget::item:hover {
        background-color: #354560;
        border-radius: 6px;
    }
    QTextEdit, QPlainTextEdit {
        background-color: #1e1e1e;
        border: 1px solid #3e3e3e;
        border-radius: 8px;
        color: #d4d4d4;
        padding: 12px;
        font-family: 'Courier New', monospace;
        font-size: 10pt;
        margin: 6px;
    }
    QPushButton {
        background-color: #0078d4;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-weight: bold;
        margin: 5px;
        font-size: 10pt;
    }
    QPushButton:hover {
        background-color: #005a9e;
        border-radius: 8px;
    }
    QPushButton:pressed {
        background-color: #003d7a;
    }
    QLabel {
        color: #e0e0e0;
        padding: 6px;
        font-weight: normal;
    }
    QTabBar::tab {
        background-color: #2d2d30;
        color: #e0e0e0;
        padding: 10px 18px;
        border: none;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
        margin-right: 2px;
        font-weight: 500;
    }
    QTabBar::tab:selected {
        background-color: #0078d4;
        color: white;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
    }
    QTabBar::tab:hover {
        background-color: #3e3e3e;
    }
    QProgressBar {
        border: 2px solid #3e3e3e;
        border-radius: 8px;
        background-color: #2d2d30;
        padding: 3px;
        margin: 8px;
        color: #e0e0e0;
    }
    QProgressBar::chunk {
        background-color: #66bb6a;
        border-radius: 6px;
    }
    QLineEdit {
        border: 2px solid #3e3e3e;
        border-radius: 8px;
        padding: 10px;
        background-color: #1e1e1e;
        color: #d4d4d4;
        margin: 6px;
    }
    QLineEdit:focus {
        border: 2px solid #0078d4;
    }
    QComboBox {
        border: 2px solid #3e3e3e;
        border-radius: 8px;
        padding: 8px;
        background-color: #1e1e1e;
        color: #d4d4d4;
        margin: 6px;
    }
    QMessageBox {
        background-color: #1e1e1e;
    }
    QMessageBox QLabel {
        color: #e0e0e0;
    }
"""
