from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit.ui.navigator import Navigator, MainPageNavigatorPageCode


class MainPage(QWidget):
    def __init__(self, navigator: Navigator):
        super().__init__()
        self.navigator = navigator

        layout = QVBoxLayout()

        self.setWindowTitle("Micokit")
        self.title_label = QLabel("Micokit")
        self.midi_automation_button = QPushButton("미디파일 자동화 작업하러 가기")
        self.about_button = QPushButton("About")

        layout.addWidget(self.title_label)
        layout.addWidget(self.midi_automation_button)
        layout.addWidget(self.about_button)

        self._set_button_navigation()

        self.setLayout(layout)

    def _set_button_navigation(self):
        self.midi_automation_button.clicked.connect(
            lambda: self.navigator.emit(MainPageNavigatorPageCode.MIDI_UPLOAD))
        self.about_button.clicked.connect(
            lambda: self.navigator.emit(MainPageNavigatorPageCode.ABOUT))
