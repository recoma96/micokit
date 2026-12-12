from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.main.ui import UiMainWindow


class MainWidget(QWidget):
    def __init__(self, navigator: Navigator):
        super().__init__()
        self.navigator = navigator
        self.ui = UiMainWindow()
        self.ui.setup_ui(self)
        self._set_button_navigation()

    def _set_button_navigation(self):
        self.ui.midi_automation_button.clicked.connect(
            lambda: self.navigator.emit(MainWindowNavigatorCode.MIDI_UPLOAD))
        self.ui.about_button.clicked.connect(
            lambda: self.navigator.emit(MainWindowNavigatorCode.ABOUT))
