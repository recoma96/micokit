from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit.ui.navigator import Navigator, MainPageNavigatorPageCode


class AboutPage(QWidget):
    def __init__(self, navigator: Navigator):
        super().__init__()
        self.navigator = navigator

        self.setWindowTitle("About micokit")
        layout = QVBoxLayout()

        self.title_label = QLabel("micokit is a MIDI utility tool.")
        self.back_button = QPushButton("뒤로")

        layout.addWidget(self.title_label)
        layout.addWidget(self.back_button)

        self.setLayout(layout)

        self._set_button_navigation()

    def _set_button_navigation(self):
        self.back_button.clicked.connect(lambda: self.navigator.emit(MainPageNavigatorPageCode.MAIN))
