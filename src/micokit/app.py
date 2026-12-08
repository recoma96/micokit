import sys
from importlib.resources import as_file, files

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from micokit.ui.main_window import MainWindow


def main() -> None:
    if sys.platform == "win32":
        # 작업 표시줄에 Python 아이콘 대신 앱 아이콘이 나오게 함
        import ctypes

        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("micokit")

    app = QApplication(sys.argv)
    app.setStyleSheet(
        files("micokit").joinpath("resources/style.qss").read_text(encoding="utf-8")
    )
    with as_file(files("micokit").joinpath("resources/icon.svg")) as icon_path:
        app.setWindowIcon(QIcon(str(icon_path)))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
