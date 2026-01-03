import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit, QComboBox, QTabWidget,
    QGroupBox, QFormLayout, QCheckBox, QRadioButton, QSlider,
    QProgressBar, QTableWidget, QTableWidgetItem, QMenuBar, QMenu,
    QToolBar, QStatusBar, QDialog, QDialogButtonBox, QFileDialog,
    QColorDialog, QFontDialog, QMessageBox, QSplitter, QScrollArea,
    QFrame, QStackedWidget, QHeaderView, QStyleFactory
)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, QRect, QCoreApplication, QLocale, QTranslator
from PyQt6.QtGui import QIcon, QPixmap, QFont, QColor, QPalette, QBrush, QLinearGradient, QRadialGradient
import math
import random
import os
import json
import csv
import datetime

class ThemeManager:
    def __init__(self):
        self.themes = {
            "Windows 11": self.get_windows11_style(),
            "Light": self.get_light_style(),
            "Dark": self.get_dark_style(),
            "Default": "",  # Empty string means no custom stylesheet
            "Red": self.get_red_style(),
            "Blue": self.get_blue_style()
        }

    def get_windows11_style(self):
        return """
        QWidget {
            background-color: #F3F3F3;
            color: #000000;
            font-family: Segoe UI;
            font-size: 12pt;
        }
        QPushButton {
            background-color: #0078D4;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #0063B1;
        }
        QLineEdit {
            background-color: white;
            border: 1px solid #CCCCCC;
            padding: 4px;
            border-radius: 4px;
        }
        QTextEdit {
            background-color: white;
            border: 1px solid #CCCCCC;
            border-radius: 4px;
        }
        QComboBox {
            background-color: white;
            border: 1px solid #CCCCCC;
            padding: 4px;
            border-radius: 4px;
        }
        QTableWidget {
            background-color: white;
            border: 1px solid #CCCCCC;
            gridline-color: #E0E0E0;
        }
        QHeaderView::section {
            background-color: #F0F0F0;
            padding: 4px;
            border: 1px solid #CCCCCC;
        }
        QLabel {
            color: #0000FF;
        }
        """

    def get_light_style(self):
        return """
        QWidget {
            background-color: #FFFFFF;
            color: #000000;
            font-family: Arial;
            font-size: 12pt;
        }
        QPushButton {
            background-color: #E0E0E0;
            color: black;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #D0D0D0;
        }
        QLineEdit {
            background-color: #F0F0F0;
            border: 1px solid #CCCCCC;
            padding: 4px;
            border-radius: 4px;
        }
        QTextEdit {
            background-color: #F0F0F0;
            border: 1px solid #CCCCCC;
            border-radius: 4px;
        }
        QComboBox {
            background-color: #F0F0F0;
            border: 1px solid #CCCCCC;
            padding: 4px;
            border-radius: 4px;
        }
        QTableWidget {
            background-color: #F0F0F0;
            border: 1px solid #CCCCCC;
            gridline-color: #E0E0E0;
        }
        QHeaderView::section {
            background-color: #E0E0E0;
            padding: 4px;
            border: 1px solid #CCCCCC;
        }
        QLabel {
            color: #000000;
        }
        """

    def get_dark_style(self):
        return """
        QWidget {
            background-color: #121212;
            color: #FFFFFF;
            font-family: Arial;
            font-size: 12pt;
        }
        QPushButton {
            background-color: #333333;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #444444;
        }
        QLineEdit {
            background-color: #222222;
            border: 1px solid #333333;
            padding: 4px;
            border-radius: 4px;
            color: white;
        }
        QTextEdit {
            background-color: #222222;
            border: 1px solid #333333;
            border-radius: 4px;
            color: white;
        }
        QComboBox {
            background-color: #222222;
            border: 1px solid #333333;
            padding: 4px;
            border-radius: 4px;
            color: white;
        }
        QTableWidget {
            background-color: #222222;
            border: 1px solid #333333;
            gridline-color: #444444;
            color: white;
        }
        QHeaderView::section {
            background-color: #333333;
            padding: 4px;
            border: 1px solid #444444;
            color: white;
        }
        QLabel {
            color: #FFFFFF;
        }
        """

    def get_red_style(self):
        return """
        QWidget {
            background-color: #FFEBEE;
            color: #B71C1C;
            font-family: Arial;
            font-size: 12pt;
        }
        QPushButton {
            background-color: #F44336;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #D32F2F;
        }
        QLineEdit {
            background-color: #FFEBEE;
            border: 1px solid #EF9A9A;
            padding: 4px;
            border-radius: 4px;
        }
        QTextEdit {
            background-color: #FFEBEE;
            border: 1px solid #EF9A9A;
            border-radius: 4px;
        }
        QComboBox {
            background-color: #FFEBEE;
            border: 1px solid #EF9A9A;
            padding: 4px;
            border-radius: 4px;
        }
        QTableWidget {
            background-color: #FFEBEE;
            border: 1px solid #EF9A9A;
            gridline-color: #EF9A9A;
        }
        QHeaderView::section {
            background-color: #EF9A9A;
            padding: 4px;
            border: 1px solid #E57373;
        }
        QLabel {
            color: #B71C1C;
        }
        """

    def get_blue_style(self):
        return """
        QWidget {
            background-color: #E3F2FD;
            color: #0D47A1;
            font-family: Arial;
            font-size: 12pt;
        }
        QPushButton {
            background-color: #2196F3;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #1976D2;
        }
        QLineEdit {
            background-color: #E3F2FD;
            border: 1px solid #90CAF9;
            padding: 4px;
            border-radius: 4px;
        }
        QTextEdit {
            background-color: #E3F2FD;
            border: 1px solid #90CAF9;
            border-radius: 4px;
        }
        QComboBox {
            background-color: #E3F2FD;
            border: 1px solid #90CAF9;
            padding: 4px;
            border-radius: 4px;
        }
        QTableWidget {
            background-color: #E3F2FD;
            border: 1px solid #90CAF9;
            gridline-color: #90CAF9;
        }
        QHeaderView::section {
            background-color: #90CAF9;
            padding: 4px;
            border: 1px solid #64B5F6;
        }
        QLabel {
            color: #0D47A1;
        }
        """

    def apply_theme(self, app, theme_name):
        if theme_name in self.themes:
            stylesheet = self.themes[theme_name]
            app.setStyleSheet(stylesheet)
            if theme_name == "Default":
                app.setStyle(QStyleFactory.create("Fusion"))

class LanguageManager:
    def __init__(self, app):
        self.app = app
        self.current_language = "English"
        self.languages = {
            "English": "en",
            "فارسی": "fa",
            "中文": "zh",
            "Русский": "ru"
        }
        self.translations = {
            "en": {
                "title": "Prime Number Finder",
                "check_prime": "Check if Prime",
                "find_primes": "Find Primes in Range",
                "number": "Number:",
                "start": "Start:",
                "end": "End:",
                "result": "Result:",
                "history": "History",
                "settings": "Settings",
                "theme": "Theme:",
                "language": "Language:",
                "export": "Export to CSV",
                "clear_history": "Clear History",
                "about": "About",
                "help": "Help",
                "exit": "Exit",
                "is_prime": "is prime.",
                "is_not_prime": "is not prime.",
                "primes_found": "Primes found:",
                "no_primes": "No primes found.",
                "invalid_input": "Invalid input.",
                "select_theme": "Select Theme",
                "select_language": "Select Language",
                "apply": "Apply",
                "cancel": "Cancel",
                "font": "Font",
                "color": "Color",
                "animation": "Enable Animation",
                "progress": "Progress",
                "table_view": "Table View",
                "list_view": "List View",
                "graph_view": "Graph View",
                "save": "Save",
                "load": "Load",
                "print": "Print",
                "share": "Share",
                "update": "Update",
                "version": "Version 1.0",
                "developer": "Developed by xAI",
                "license": "Open Source",
                "contact": "Contact Us",
                "feedback": "Feedback",
                "bug_report": "Report Bug",
                "feature_request": "Request Feature",
                "donate": "Donate",
                "tutorial": "Tutorial",
                "faq": "FAQ",
                "documentation": "Documentation",
                "community": "Community",
                "forum": "Forum",
                "blog": "Blog",
                "news": "News",
                "events": "Events",
                "partners": "Partners",
                "sponsors": "Sponsors",
                "credits": "Credits",
                "acknowledgments": "Acknowledgments",
                "privacy_policy": "Privacy Policy",
                "terms_of_service": "Terms of Service",
                "copyright": "Copyright © 2026",
                "extra1": "Extra Option 1",
                "extra2": "Extra Option 2",
                "extra3": "Extra Option 3",
                "extra4": "Extra Option 4",
                "extra5": "Extra Option 5",
                "extra6": "Extra Option 6",
                "extra7": "Extra Option 7",
                "extra8": "Extra Option 8",
                "extra9": "Extra Option 9",
                "extra10": "Extra Option 10",
                "extra11": "Extra Option 11",
                "extra12": "Extra Option 12",
                "extra13": "Extra Option 13",
                "extra14": "Extra Option 14",
                "extra15": "Extra Option 15",
                "extra16": "Extra Option 16",
                "extra17": "Extra Option 17",
                "extra18": "Extra Option 18",
                "extra19": "Extra Option 19",
                "extra20": "Extra Option 20",
                "extra21": "Extra Option 21",
                "extra22": "Extra Option 22",
                "extra23": "Extra Option 23",
                "extra24": "Extra Option 24",
                "extra25": "Extra Option 25",
                "extra26": "Extra Option 26",
                "extra27": "Extra Option 27",
                "extra28": "Extra Option 28",
                "extra29": "Extra Option 29",
                "extra30": "Extra Option 30",
                "extra31": "Extra Option 31",
                "extra32": "Extra Option 32",
                "extra33": "Extra Option 33",
                "extra34": "Extra Option 34",
                "extra35": "Extra Option 35",
                "extra36": "Extra Option 36",
                "extra37": "Extra Option 37",
                "extra38": "Extra Option 38",
                "extra39": "Extra Option 39",
                "extra40": "Extra Option 40",
                "extra41": "Extra Option 41",
                "extra42": "Extra Option 42",
                "extra43": "Extra Option 43",
                "extra44": "Extra Option 44",
                "extra45": "Extra Option 45",
                "extra46": "Extra Option 46",
                "extra47": "Extra Option 47",
                "extra48": "Extra Option 48",
                "extra49": "Extra Option 49",
                "extra50": "Extra Option 50",
            },
            "fa": {
                "title": "یافتن عدد اول",
                "check_prime": "بررسی اول بودن",
                "find_primes": "یافتن اعداد اول در محدوده",
                "number": "عدد:",
                "start": "شروع:",
                "end": "پایان:",
                "result": "نتیجه:",
                "history": "تاریخچه",
                "settings": "تنظیمات",
                "theme": "تم:",
                "language": "زبان:",
                "export": "خروجی به CSV",
                "clear_history": "پاک کردن تاریخچه",
                "about": "درباره",
                "help": "کمک",
                "exit": "خروج",
                "is_prime": "عدد اول است.",
                "is_not_prime": "عدد اول نیست.",
                "primes_found": "اعداد اول یافت شده:",
                "no_primes": "هیچ عدد اولی یافت نشد.",
                "invalid_input": "ورودی نامعتبر.",
                "select_theme": "انتخاب تم",
                "select_language": "انتخاب زبان",
                "apply": "اعمال",
                "cancel": "لغو",
                "font": "فونت",
                "color": "رنگ",
                "animation": "فعال کردن انیمیشن",
                "progress": "پیشرفت",
                "table_view": "نمایش جدول",
                "list_view": "نمایش لیست",
                "graph_view": "نمایش گراف",
                "save": "ذخیره",
                "load": "بارگیری",
                "print": "چاپ",
                "share": "اشتراک گذاری",
                "update": "به روز رسانی",
                "version": "نسخه 1.0",
                "developer": "توسعه یافته توسط xAI",
                "license": "کد باز",
                "contact": "تماس با ما",
                "feedback": "بازخورد",
                "bug_report": "گزارش باگ",
                "feature_request": "درخواست ویژگی",
                "donate": "کمک مالی",
                "tutorial": "آموزش",
                "faq": "سوالات متداول",
                "documentation": "مستندات",
                "community": "جامعه",
                "forum": "فروم",
                "blog": "بلاگ",
                "news": "اخبار",
                "events": "رویدادها",
                "partners": "شرکا",
                "sponsors": "حامیان",
                "credits": "اعتبارات",
                "acknowledgments": "تشکرها",
                "privacy_policy": "سیاست حفظ حریم خصوصی",
                "terms_of_service": "شرایط خدمات",
                "copyright": "کپی رایت © 2026",
                "extra1": "گزینه اضافی 1",
                "extra2": "گزینه اضافی 2",
                "extra3": "گزینه اضافی 3",
                "extra4": "گزینه اضافی 4",
                "extra5": "گزینه اضافی 5",
                "extra6": "گزینه اضافی 6",
                "extra7": "گزینه اضافی 7",
                "extra8": "گزینه اضافی 8",
                "extra9": "گزینه اضافی 9",
                "extra10": "گزینه اضافی 10",
                "extra11": "گزینه اضافی 11",
                "extra12": "گزینه اضافی 12",
                "extra13": "گزینه اضافی 13",
                "extra14": "گزینه اضافی 14",
                "extra15": "گزینه اضافی 15",
                "extra16": "گزینه اضافی 16",
                "extra17": "گزینه اضافی 17",
                "extra18": "گزینه اضافی 18",
                "extra19": "گزینه اضافی 19",
                "extra20": "گزینه اضافی 20",
                "extra21": "گزینه اضافی 21",
                "extra22": "گزینه اضافی 22",
                "extra23": "گزینه اضافی 23",
                "extra24": "گزینه اضافی 24",
                "extra25": "گزینه اضافی 25",
                "extra26": "گزینه اضافی 26",
                "extra27": "گزینه اضافی 27",
                "extra28": "گزینه اضافی 28",
                "extra29": "گزینه اضافی 29",
                "extra30": "گزینه اضافی 30",
                "extra31": "گزینه اضافی 31",
                "extra32": "گزینه اضافی 32",
                "extra33": "گزینه اضافی 33",
                "extra34": "گزینه اضافی 34",
                "extra35": "گزینه اضافی 35",
                "extra36": "گزینه اضافی 36",
                "extra37": "گزینه اضافی 37",
                "extra38": "گزینه اضافی 38",
                "extra39": "گزینه اضافی 39",
                "extra40": "گزینه اضافی 40",
                "extra41": "گزینه اضافی 41",
                "extra42": "گزینه اضافی 42",
                "extra43": "گزینه اضافی 43",
                "extra44": "گزینه اضافی 44",
                "extra45": "گزینه اضافی 45",
                "extra46": "گزینه اضافی 46",
                "extra47": "گزینه اضافی 47",
                "extra48": "گزینه اضافی 48",
                "extra49": "گزینه اضافی 49",
                "extra50": "گزینه اضافی 50",
            },
            "zh": {
                "title": "查找素数",
                "check_prime": "检查是否为素数",
                "find_primes": "在范围内查找素数",
                "number": "数字:",
                "start": "开始:",
                "end": "结束:",
                "result": "结果:",
                "history": "历史",
                "settings": "设置",
                "theme": "主题:",
                "language": "语言:",
                "export": "导出到CSV",
                "clear_history": "清除历史",
                "about": "关于",
                "help": "帮助",
                "exit": "退出",
                "is_prime": "是素数。",
                "is_not_prime": "不是素数。",
                "primes_found": "找到的素数:",
                "no_primes": "未找到素数。",
                "invalid_input": "无效输入。",
                "select_theme": "选择主题",
                "select_language": "选择语言",
                "apply": "应用",
                "cancel": "取消",
                "font": "字体",
                "color": "颜色",
                "animation": "启用动画",
                "progress": "进度",
                "table_view": "表格视图",
                "list_view": "列表视图",
                "graph_view": "图表视图",
                "save": "保存",
                "load": "加载",
                "print": "打印",
                "share": "分享",
                "update": "更新",
                "version": "版本 1.0",
                "developer": "由 xAI 开发",
                "license": "开源",
                "contact": "联系我们",
                "feedback": "反馈",
                "bug_report": "报告错误",
                "feature_request": "请求功能",
                "donate": "捐赠",
                "tutorial": "教程",
                "faq": "常见问题",
                "documentation": "文档",
                "community": "社区",
                "forum": "论坛",
                "blog": "博客",
                "news": "新闻",
                "events": "事件",
                "partners": "合作伙伴",
                "sponsors": "赞助商",
                "credits": "鸣谢",
                "acknowledgments": "致谢",
                "privacy_policy": "隐私政策",
                "terms_of_service": "服务条款",
                "copyright": "版权 © 2026",
                "extra1": "额外选项1",
                "extra2": "额外选项2",
                "extra3": "额外选项3",
                "extra4": "额外选项4",
                "extra5": "额外选项5",
                "extra6": "额外选项6",
                "extra7": "额外选项7",
                "extra8": "额外选项8",
                "extra9": "额外选项9",
                "extra10": "额外选项10",
                "extra11": "额外选项11",
                "extra12": "额外选项12",
                "extra13": "额外选项13",
                "extra14": "额外选项14",
                "extra15": "额外选项15",
                "extra16": "额外选项16",
                "extra17": "额外选项17",
                "extra18": "额外选项18",
                "extra19": "额外选项19",
                "extra20": "额外选项20",
                "extra21": "额外选项21",
                "extra22": "额外选项22",
                "extra23": "额外选项23",
                "extra24": "额外选项24",
                "extra25": "额外选项25",
                "extra26": "额外选项26",
                "extra27": "额外选项27",
                "extra28": "额外选项28",
                "extra29": "额外选项29",
                "extra30": "额外选项30",
                "extra31": "额外选项31",
                "extra32": "额外选项32",
                "extra33": "额外选项33",
                "extra34": "额外选项34",
                "extra35": "额外选项35",
                "extra36": "额外选项36",
                "extra37": "额外选项37",
                "extra38": "额外选项38",
                "extra39": "额外选项39",
                "extra40": "额外选项40",
                "extra41": "额外选项41",
                "extra42": "额外选项42",
                "extra43": "额外选项43",
                "extra44": "额外选项44",
                "extra45": "额外选项45",
                "extra46": "额外选项46",
                "extra47": "额外选项47",
                "extra48": "额外选项48",
                "extra49": "额外选项49",
                "extra50": "额外选项50",
            },
            "ru": {
                "title": "Поиск простых чисел",
                "check_prime": "Проверить на простоту",
                "find_primes": "Найти простые числа в диапазоне",
                "number": "Число:",
                "start": "Начало:",
                "end": "Конец:",
                "result": "Результат:",
                "history": "История",
                "settings": "Настройки",
                "theme": "Тема:",
                "language": "Язык:",
                "export": "Экспорт в CSV",
                "clear_history": "Очистить историю",
                "about": "О программе",
                "help": "Помощь",
                "exit": "Выход",
                "is_prime": "является простым.",
                "is_not_prime": "не является простым.",
                "primes_found": "Найденные простые числа:",
                "no_primes": "Простые числа не найдены.",
                "invalid_input": "Неверный ввод.",
                "select_theme": "Выбрать тему",
                "select_language": "Выбрать язык",
                "apply": "Применить",
                "cancel": "Отмена",
                "font": "Шрифт",
                "color": "Цвет",
                "animation": "Включить анимацию",
                "progress": "Прогресс",
                "table_view": "Таблица",
                "list_view": "Список",
                "graph_view": "График",
                "save": "Сохранить",
                "load": "Загрузить",
                "print": "Печать",
                "share": "Поделиться",
                "update": "Обновить",
                "version": "Версия 1.0",
                "developer": "Разработано xAI",
                "license": "Открытый исходный код",
                "contact": "Связаться с нами",
                "feedback": "Обратная связь",
                "bug_report": "Сообщить об ошибке",
                "feature_request": "Запрос функции",
                "donate": "Пожертвовать",
                "tutorial": "Руководство",
                "faq": "ЧаВО",
                "documentation": "Документация",
                "community": "Сообщество",
                "forum": "Форум",
                "blog": "Блог",
                "news": "Новости",
                "events": "События",
                "partners": "Партнеры",
                "sponsors": "Спонсоры",
                "credits": "Благодарности",
                "acknowledgments": "Признательности",
                "privacy_policy": "Политика конфиденциальности",
                "terms_of_service": "Условия обслуживания",
                "copyright": "Авторские права © 2026",
                "extra1": "Дополнительная опция 1",
                "extra2": "Дополнительная опция 2",
                "extra3": "Дополнительная опция 3",
                "extra4": "Дополнительная опция 4",
                "extra5": "Дополнительная опция 5",
                "extra6": "Дополнительная опция 6",
                "extra7": "Дополнительная опция 7",
                "extra8": "Дополнительная опция 8",
                "extra9": "Дополнительная опция 9",
                "extra10": "Дополнительная опция 10",
                "extra11": "Дополнительная опция 11",
                "extra12": "Дополнительная опция 12",
                "extra13": "Дополнительная опция 13",
                "extra14": "Дополнительная опция 14",
                "extra15": "Дополнительная опция 15",
                "extra16": "Дополнительная опция 16",
                "extra17": "Дополнительная опция 17",
                "extra18": "Дополнительная опция 18",
                "extra19": "Дополнительная опция 19",
                "extra20": "Дополнительная опция 20",
                "extra21": "Дополнительная опция 21",
                "extra22": "Дополнительная опция 22",
                "extra23": "Дополнительная опция 23",
                "extra24": "Дополнительная опция 24",
                "extra25": "Дополнительная опция 25",
                "extra26": "Дополнительная опция 26",
                "extra27": "Дополнительная опция 27",
                "extra28": "Дополнительная опция 28",
                "extra29": "Дополнительная опция 29",
                "extra30": "Дополнительная опция 30",
                "extra31": "Дополнительная опция 31",
                "extra32": "Дополнительная опция 32",
                "extra33": "Дополнительная опция 33",
                "extra34": "Дополнительная опция 34",
                "extra35": "Дополнительная опция 35",
                "extra36": "Дополнительная опция 36",
                "extra37": "Дополнительная опция 37",
                "extra38": "Дополнительная опция 38",
                "extra39": "Дополнительная опция 39",
                "extra40": "Дополнительная опция 40",
                "extra41": "Дополнительная опция 41",
                "extra42": "Дополнительная опция 42",
                "extra43": "Дополнительная опция 43",
                "extra44": "Дополнительная опция 44",
                "extra45": "Дополнительная опция 45",
                "extra46": "Дополнительная опция 46",
                "extra47": "Дополнительная опция 47",
                "extra48": "Дополнительная опция 48",
                "extra49": "Дополнительная опция 49",
                "extra50": "Дополнительная опция 50",
            }
        }

    def set_language(self, language):
        self.current_language = language
        lang_code = self.languages.get(language, "en")
        direction = Qt.LayoutDirection.RightToLeft if lang_code in ["fa", "ar", "he"] else Qt.LayoutDirection.LeftToRight
        self.app.setLayoutDirection(direction)

    def tr(self, key):
        lang_code = self.languages.get(self.current_language, "en")
        return self.translations.get(lang_code, {}).get(key, key)

class PrimeFinder:
    @staticmethod
    def is_prime(n):
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    @staticmethod
    def find_primes(start, end):
        primes = []
        for num in range(max(start, 2), end + 1):
            if PrimeFinder.is_prime(num):
                primes.append(num)
        return primes

class HistoryManager:
    def __init__(self):
        self.history = []

    def add_entry(self, entry):
        self.history.append(entry)

    def clear(self):
        self.history.clear()

    def export_to_csv(self, filename):
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Timestamp", "Operation", "Input", "Result"])
            for entry in self.history:
                writer.writerow(entry)

class SettingsDialog(QDialog):
    def __init__(self, parent, lang_manager, theme_manager):
        super().__init__(parent)
        self.lang_manager = lang_manager
        self.theme_manager = theme_manager
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle(self.lang_manager.tr("settings"))
        layout = QVBoxLayout()
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Windows 11", "Light", "Dark", "Default", "Red", "Blue"])
        layout.addWidget(QLabel(self.lang_manager.tr("theme")))
        layout.addWidget(self.theme_combo)

        self.lang_combo = QComboBox()
        self.lang_combo.addItems(["English", "فارسی", "中文", "Русский"])
        layout.addWidget(QLabel(self.lang_manager.tr("language")))
        layout.addWidget(self.lang_combo)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        self.setLayout(layout)

    def accept(self):
        theme = self.theme_combo.currentText()
        language = self.lang_combo.currentText()
        self.theme_manager.apply_theme(QApplication.instance(), theme)
        self.lang_manager.set_language(language)
        self.parent().update_ui_texts()
        super().accept()

class AboutDialog(QDialog):
    def __init__(self, parent, lang_manager):
        super().__init__(parent)
        self.lang_manager = lang_manager
        layout = QVBoxLayout()
        label = QTextEdit()
        label.setReadOnly(True)
        text = f"{self.lang_manager.tr('developer')}\n{self.lang_manager.tr('version')}\n{self.lang_manager.tr('copyright')}"
        label.setPlainText(text)
        layout.addWidget(label)
        button = QPushButton(self.lang_manager.tr("cancel"))
        button.clicked.connect(self.close)
        layout.addWidget(button)
        self.setLayout(layout)
        self.setWindowTitle(self.lang_manager.tr("about"))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.theme_manager = ThemeManager()
        self.lang_manager = LanguageManager(QApplication.instance())
        self.history_manager = HistoryManager()
        self.animation_enabled = True
        self.init_ui()
        self.theme_manager.apply_theme(QApplication.instance(), "Windows 11")
        self.lang_manager.set_language("English")

    def init_ui(self):
        self.update_ui_texts()
        self.setGeometry(100, 100, 900, 700)

        menubar = self.menuBar()
        file_menu = menubar.addMenu(self.lang_manager.tr("file"))
        file_menu.addAction(self.lang_manager.tr("exit"), self.close)

        settings_menu = menubar.addMenu(self.lang_manager.tr("settings"))
        settings_menu.addAction(self.lang_manager.tr("settings"), self.open_settings)

        help_menu = menubar.addMenu(self.lang_manager.tr("help"))
        help_menu.addAction(self.lang_manager.tr("about"), self.open_about)

        toolbar = QToolBar()
        toolbar.addAction(self.lang_manager.tr("check_prime"), self.check_prime)
        toolbar.addAction(self.lang_manager.tr("find_primes"), self.find_primes_range)
        self.addToolBar(toolbar)

        statusbar = QStatusBar()
        self.setStatusBar(statusbar)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        tab_widget = QTabWidget()
        main_layout.addWidget(tab_widget)

        # Tab 1: Check Prime
        check_tab = QWidget()
        check_layout = QFormLayout()
        self.number_input = QLineEdit()
        check_layout.addRow(QLabel(self.lang_manager.tr("number")), self.number_input)
        check_button = QPushButton(self.lang_manager.tr("check_prime"))
        check_button.clicked.connect(self.check_prime)
        check_layout.addWidget(check_button)
        self.result_label = QLabel()
        self.result_label.setStyleSheet("font-size: 14pt; font-weight: bold; color: #0000FF;")
        check_layout.addWidget(self.result_label)
        check_tab.setLayout(check_layout)
        tab_widget.addTab(check_tab, self.lang_manager.tr("check_prime"))

        # Tab 2: Find Primes
        find_tab = QWidget()
        find_layout = QFormLayout()
        self.start_input = QLineEdit("2")
        self.end_input = QLineEdit("1000")
        find_layout.addRow(QLabel(self.lang_manager.tr("start")), self.start_input)
        find_layout.addRow(QLabel(self.lang_manager.tr("end")), self.end_input)
        find_button = QPushButton(self.lang_manager.tr("find_primes"))
        find_button.clicked.connect(self.find_primes_range)
        find_layout.addWidget(find_button)
        self.primes_text = QTextEdit()
        self.primes_text.setReadOnly(True)
        find_layout.addWidget(self.primes_text)
        find_tab.setLayout(find_layout)
        tab_widget.addTab(find_tab, self.lang_manager.tr("find_primes"))

        # Tab 3: History
        history_tab = QWidget()
        history_layout = QVBoxLayout()
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(4)
        self.history_table.setHorizontalHeaderLabels(["Timestamp", "Operation", "Input", "Result"])
        self.history_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        history_layout.addWidget(self.history_table)
        btn_layout = QHBoxLayout()
        clear_button = QPushButton(self.lang_manager.tr("clear_history"))
        clear_button.clicked.connect(self.clear_history)
        export_button = QPushButton(self.lang_manager.tr("export"))
        export_button.clicked.connect(self.export_history)
        btn_layout.addWidget(clear_button)
        btn_layout.addWidget(export_button)
        history_layout.addLayout(btn_layout)
        history_tab.setLayout(history_layout)
        tab_widget.addTab(history_tab, self.lang_manager.tr("history"))

        # Extra options tab
        extra_group = QGroupBox("گزینه‌های اضافی / Extra Options")
        extra_layout = QVBoxLayout()
        for i in range(1, 51):
            checkbox = QCheckBox(self.lang_manager.tr(f"extra{i}"))
            extra_layout.addWidget(checkbox)
        extra_group.setLayout(extra_layout)
        scroll_area = QScrollArea()
        scroll_area.setWidget(extra_group)
        scroll_area.setWidgetResizable(True)
        tab_widget.addTab(scroll_area, "Extras")

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)

    def update_ui_texts(self):
        self.setWindowTitle(self.lang_manager.tr("title"))

    def open_settings(self):
        dialog = SettingsDialog(self, self.lang_manager, self.theme_manager)
        dialog.exec()

    def open_about(self):
        dialog = AboutDialog(self, self.lang_manager)
        dialog.exec()

    def check_prime(self):
        try:
            num = int(self.number_input.text())
            if num < 0:
                raise ValueError
            result = self.lang_manager.tr("is_prime") if PrimeFinder.is_prime(num) else self.lang_manager.tr("is_not_prime")
            self.result_label.setText(f"{num} {result}")
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.history_manager.add_entry([timestamp, "Check Prime", str(num), result])
            self.update_history_table()
        except ValueError:
            QMessageBox.warning(self, "Error", self.lang_manager.tr("invalid_input"))

    def find_primes_range(self):
        try:
            start = int(self.start_input.text())
            end = int(self.end_input.text())
            if start > end or start < 0 or end < 0:
                raise ValueError
            self.progress_bar.setVisible(True)
            self.progress_bar.setRange(start, end)
            primes = PrimeFinder.find_primes(start, end)
            if primes:
                text = self.lang_manager.tr("primes_found") + "\n" + ", ".join(map(str, primes))
                result_summary = f"{len(primes)} primes"
            else:
                text = self.lang_manager.tr("no_primes")
                result_summary = "None"
            self.primes_text.setPlainText(text)
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.history_manager.add_entry([timestamp, "Find Range", f"{start}-{end}", result_summary])
            self.update_history_table()
            self.progress_bar.setVisible(False)
        except ValueError:
            QMessageBox.warning(self, "Error", self.lang_manager.tr("invalid_input"))
            self.progress_bar.setVisible(False)

    def update_history_table(self):
        self.history_table.setRowCount(len(self.history_manager.history))
        for row, entry in enumerate(self.history_manager.history):
            for col, item in enumerate(entry):
                self.history_table.setItem(row, col, QTableWidgetItem(str(item)))

    def clear_history(self):
        self.history_manager.clear()
        self.update_history_table()

    def export_history(self):
        filename, _ = QFileDialog.getSaveFileName(self, "Export History", "", "CSV Files (*.csv)")
        if filename:
            self.history_manager.export_to_csv(filename)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())