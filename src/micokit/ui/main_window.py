from PySide6.QtWidgets import (
    QMainWindow,
    QStackedWidget,
)

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.about_widget import AboutWidget
from micokit.ui.widgets.midi_upload_widget import MidiUploadWidget
from micokit.ui.widgets.main_widget import MainWidget


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("micokit")
        self.resize(600, 400)
        self._set_widget_navigation()

    def _set_widget_navigation(self):
        self.navigator = Navigator()

        # 스택 및 하위 위젯 구성
        self.stack = QStackedWidget()
        self.widgets = {
            MainWindowNavigatorCode.MAIN: MainWidget(self.navigator),
            MainWindowNavigatorCode.MIDI_UPLOAD: MidiUploadWidget(self.navigator),
            MainWindowNavigatorCode.ABOUT: AboutWidget(self.navigator),
        }

        for widget in self.widgets.values():
            self.stack.addWidget(widget)

        self.setCentralWidget(self.stack)

        self.navigator.navigate_to.connect(lambda widget_name: self.stack.setCurrentWidget(self.widgets[widget_name]))
