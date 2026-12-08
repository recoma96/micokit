import sys
from importlib.resources import files

from PySide6.QtWidgets import QApplication

from micokit.ui.main_window import MainWindow


def main() -> None:
    app = QApplication(sys.argv)
    app.setStyleSheet(
        files("micokit").joinpath("resources/style.qss").read_text(encoding="utf-8")
    )
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
