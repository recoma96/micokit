from PySide6.QtWidgets import (
    QMainWindow,
    QStackedWidget,
)

from micokit.ui.navigator import Navigator, MainPageNavigatorPageCode
from micokit.ui.pages.about_page import AboutPage
from micokit.ui.pages.midi_upload_page import MidiUploadPage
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
            MainPageNavigatorPageCode.MAIN: MainPage(self.navigator),
            MainPageNavigatorPageCode.MIDI_UPLOAD: MidiUploadPage(self.navigator),
            MainPageNavigatorPageCode.ABOUT: AboutPage(self.navigator),
        }

        for page in self.pages.values():
            self.stack.addWidget(page)

        self.setCentralWidget(self.stack)

        self.navigator.navigate_to.connect(lambda page_name: self.stack.setCurrentWidget(self.pages[page_name]))
