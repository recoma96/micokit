from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit.ui.navigator import Navigator, NavigatorPageCode


class MainPage(QWidget):
    def __init__(self, navigator: Navigator):
        super().__init__()
        self.navigator = navigator

        layout = QVBoxLayout()

        self.setWindowTitle("Micokit")
        self.title_label = QLabel("Micokit")
        self.c11_copy_velocity_button = QPushButton("Velocity를 CC11로 복사하러 가기")
        self.about_button = QPushButton("About")

        layout.addWidget(self.title_label)
        layout.addWidget(self.c11_copy_velocity_button)
        layout.addWidget(self.about_button)

        self._set_button_navigation()

        self.setLayout(layout)

    def _set_button_navigation(self):
        self.c11_copy_velocity_button.clicked.connect(lambda: self.navigator.emit(NavigatorPageCode.C11_COPY_VELOCITY))
        self.about_button.clicked.connect(lambda: self.navigator.emit(NavigatorPageCode.ABOUT))
