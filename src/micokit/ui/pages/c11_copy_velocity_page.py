from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget, QPushButton

from micokit.ui.navigator import Navigator, NavigatorPageCode


class C11CopyVelocityPage(QWidget):
    def __init__(self, navigator: Navigator) -> None:
        super().__init__()
        self.navigator = navigator
        self.setWindowTitle("Velocity를 CC11로 복사하기")

        self.main_layout = QVBoxLayout()

        self.title_label = QLabel("Velocity를 CC11로 복사하는 페이지입니다.")
        self.back_button = QPushButton("뒤로가기")

        self.main_layout.addWidget(self.title_label)
        self.main_layout.addWidget(self.back_button)

        self.setLayout(self.main_layout)

        self._self_button_navigation()


    def _self_button_navigation(self):
        self.back_button.clicked.connect(lambda: self.navigator.emit(NavigatorPageCode.MAIN))

