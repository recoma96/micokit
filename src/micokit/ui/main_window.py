from PySide6.QtWidgets import (
    QMainWindow,
    QStackedWidget,
)

from micokit.ui.navigator import Navigator, NavigatorPageCode
from micokit.ui.pages.about_page import AboutPage
from micokit.ui.pages.c11_copy_velocity_page import C11CopyVelocityPage
from micokit.ui.pages.main_page import MainPage


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("micokit")
        self.resize(600, 400)
        self._set_page_navigation()

    def _set_page_navigation(self):
        self.navigator = Navigator()

        # 스택 및 하위 페이지 구성
        self.stack = QStackedWidget()
        self.pages = {
            NavigatorPageCode.MAIN: MainPage(self.navigator),
            NavigatorPageCode.C11_COPY_VELOCITY: C11CopyVelocityPage(self.navigator),
            NavigatorPageCode.ABOUT: AboutPage(self.navigator),
        }

        for page in self.pages.values():
            self.stack.addWidget(page)

        self.setCentralWidget(self.stack)

        self.navigator.navigate_to.connect(lambda page_name: self.stack.setCurrentWidget(self.pages[page_name]))
