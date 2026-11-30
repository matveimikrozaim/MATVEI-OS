import sys
import platform
from datetime import datetime

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QLineEdit, QTextEdit, QMessageBox,
    QDialog, QPlainTextEdit
)


GREEN = "#39ff88"
BG = "#080d0b"
PANEL = "#101a15"
MUTED = "#91a99a"


class AppWindow(QDialog):
    def __init__(self, title, parent=None, content=None, size=(560, 360)):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(*size)
        self.setStyleSheet(f"""
            QDialog {{ background: {BG}; color: #eafff1; }}
            QLabel {{ color: #eafff1; }}
            QTextEdit, QPlainTextEdit, QLineEdit {{
                background: #050907; color: {GREEN};
                border: 1px solid #24583b; padding: 8px;
                selection-background-color: #1d7043;
            }}
            QPushButton {{
                background: #14251b; color: {GREEN};
                border: 1px solid #287447; padding: 8px 14px;
            }}
            QPushButton:hover {{ background: #1d3b29; }}
        """)
        layout = QVBoxLayout(self)
        heading = QLabel(title.upper())
        heading.setStyleSheet(f"color:{GREEN};font-size:18px;font-weight:bold;")
        layout.addWidget(heading)
        if content is not None:
            layout.addWidget(content)


class MatveiOS(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MATVEI OS 3.0")
        self.setStyleSheet(f"""
            QMainWindow, QWidget {{ background: {BG}; color: #eafff1; }}
            QLabel {{ color: #eafff1; }}
            QPushButton {{
                background: {PANEL}; color: {GREEN};
                border: 1px solid #24583b; border-radius: 8px;
                padding: 10px; text-align: left;
            }}
            QPushButton:hover {{ background: #1a3022; border-color: {GREEN}; }}
            QLineEdit {{
                background: #050907; color: {GREEN};
                border: 1px solid #24583b; border-radius: 6px; padding: 8px;
            }}
        """)

        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(26, 22, 26, 12)
        root.setSpacing(14)

        top = QHBoxLayout()
        logo = QLabel("M")
        logo.setFixedSize(46, 46)
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet(
            f"background:#10251a;border:2px solid {GREEN};"
            f"border-radius:12px;color:{GREEN};font-size:28px;font-weight:bold;"
        )
        brand = QVBoxLayout()
        name = QLabel("MATVEI OS <span style='color:#39ff88'>3.0</span>")
        name.setStyleSheet("font-size:22px;font-weight:bold;")
        sub = QLabel("YOUR DESKTOP. YOUR RULES.")
        sub.setStyleSheet(f"color:{MUTED};font-size:10px;letter-spacing:2px;")
        brand.addWidget(name)
        brand.addWidget(sub)
        top.addWidget(logo)
        top.addLayout(brand)
        top.addStretch()
        self.clock = QLabel()
        self.clock.setStyleSheet(f"color:{GREEN};font-size:17px;font-weight:bold;")
        top.addWidget(self.clock)
        root.addLayout(top)

        welcome = QLabel("Добро пожаловать.")
        welcome.setStyleSheet("font-size:30px;font-weight:600;")
        root.addWidget(welcome)
        hint = QLabel("Выбери приложение. Это экспериментальная оболочка, а не замена Windows/Linux.")
        hint.setStyleSheet(f"color:{MUTED};")
        root.addWidget(hint)

        grid = QGridLayout()
        grid.setSpacing(12)
        items = [
            ("▣   МОЙ КОМПЬЮТЕР", self.system_info),
            ("⌘   ТЕРМИНАЛ", self.terminal),
            ("▤   ЗАМЕТКИ", self.notes),
            ("⚙   НАСТРОЙКИ", self.settings),
            ("◎   О MATVEI OS", self.about),
            ("↗   ВЫХОД", self.exit_app),
        ]
        for index, (label, callback) in enumerate(items):
            button = QPushButton(label)
            button.setMinimumHeight(78)
            button.setFont(QFont("Consolas", 11, QFont.Bold))
            button.clicked.connect(callback)
            grid.addWidget(button, index // 3, index % 3)
        root.addLayout(grid)
        root.addStretch()

        footer = QHBoxLayout()
        status = QLabel("● SYSTEM ONLINE")
        status.setStyleSheet(f"color:{GREEN};font-size:11px;")
        footer.addWidget(status)
        footer.addStretch()
        footer.addWidget(QLabel("MATVEIMIKROZAIM  •  BUILD 3.0.0"))
        root.addLayout(footer)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)
        self.update_clock()

    def update_clock(self):
        self.clock.setText(datetime.now().strftime("%H:%M:%S   •   %d.%m.%Y"))

    def open_dialog(self, title, widget, size=(560, 360)):
        dialog = AppWindow(title, self, widget, size)
        dialog.exec()

    def system_info(self):
        text = QPlainTextEdit()
        text.setReadOnly(True)
        text.setPlainText(
            "MATVEI OS 3.0 — SYSTEM INFORMATION\n"
            "----------------------------------\n"
            f"Operating system: {platform.system()}\n"
            f"OS version: {platform.version()}\n"
            f"Architecture: {platform.machine()}\n"
            f"Python: {platform.python_version()}\n"
            f"Device: {platform.node()}\n\n"
            "MATVEI OS is running as an application.\n"
            "Your original operating system remains in control."
        )
        self.open_dialog("Мой компьютер", text)

    def terminal(self):
        container = QWidget()
        layout = QVBoxLayout(container)
        output = QPlainTextEdit()
        output.setReadOnly(True)
        output.setPlainText(
            "MATVEI OS 3.0 [Safe Terminal]\n"
            "Напиши help, чтобы увидеть команды.\n"
        )
        line = QLineEdit()
        line.setPlaceholderText("matvei@os:~$ ")
        layout.addWidget(output)
        layout.addWidget(line)

        def execute():
            cmd = line.text().strip()
            line.clear()
            if not cmd:
                return
            answers = {
                "help": "Команды: help, about, date, system, clear, exit",
                "about": "MATVEI OS 3.0 — экспериментальная оболочка.",
                "date": datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
                "system": f"{platform.system()} / {platform.machine()} / Python {platform.python_version()}",
                "clear": None,
                "exit": "Закрой окно терминала кнопкой закрытия."
            }
            if cmd == "clear":
                output.clear()
                return
            result = answers.get(cmd, "Неизвестная команда. Введи help.")
            output.appendPlainText(f"matvei@os:~$ {cmd}\n{result}")
        line.returnPressed.connect(execute)
        self.open_dialog("Терминал", container, (650, 420))

    def notes(self):
        editor = QTextEdit()
        editor.setPlaceholderText("Твои заметки...")
        self.open_dialog("Заметки", editor, (600, 420))

    def settings(self):
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.addWidget(QLabel("Настройки интерфейса"))
        layout.addWidget(QLabel("• Режим: полноэкранный"))
        layout.addWidget(QLabel("• Тема: чёрная / неоново-зелёная"))
        layout.addWidget(QLabel("• Платформа: Windows и Linux"))
        layout.addWidget(QLabel("• Версия: 3.0.0"))
        close = QPushButton("Закрыть")
        close.clicked.connect(lambda: panel.window().accept())
        layout.addWidget(close)
        self.open_dialog("Настройки", panel)

    def about(self):
        QMessageBox.information(
            self, "О MATVEI OS",
            "MATVEI OS 3.0\n\n"
            "Авторская экспериментальная оболочка.\n"
            "Работает поверх Windows и Linux.\n"
            "Это не отдельная операционная система."
        )

    def exit_app(self):
        answer = QMessageBox.question(
            self, "Выход", "Закрыть MATVEI OS 3.0?",
            QMessageBox.Yes | QMessageBox.No
        )
        if answer == QMessageBox.Yes:
            self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("MATVEI OS 3.0")
    window = MatveiOS()
    window.showFullScreen()
    sys.exit(app.exec())
