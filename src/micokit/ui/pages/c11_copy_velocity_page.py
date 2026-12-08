from PySide6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QVBoxLayout, QWidget, QPushButton

from micokit.ui.navigator import Navigator, NavigatorPageCode


class C11CopyVelocityPage(QWidget):
    def __init__(self, navigator: Navigator) -> None:
        super().__init__()
        self.navigator = navigator
        self.setWindowTitle("Velocity를 CC11로 복사하기")

        self.main_layout = QVBoxLayout()
        self.file_layout = QHBoxLayout()

        self.file_layout_path_input = QLineEdit()
        self.file_layout_path_input.setPlaceholderText("첨부할 파일을 선택하세요.")
        self.file_layout_path_input.setReadOnly(True)

        self.file_layout_browse_button = QPushButton("파일 첨부")
        self.file_layout_clear_button = QPushButton("초기화")

        self.title_label = QLabel("Velocity를 CC11로 복사하는 페이지입니다.")
        self.back_button = QPushButton("뒤로가기")

        self.file_layout.addWidget(self.file_layout_path_input)
        self.file_layout.addWidget(self.file_layout_browse_button)
        self.file_layout.addWidget(self.file_layout_clear_button)

        self.main_layout.addWidget(self.title_label)
        self.main_layout.addLayout(self.file_layout)
        self.main_layout.addWidget(self.back_button)

        self.setLayout(self.main_layout)

        self._self_button_navigation()


    def _self_button_navigation(self):
        self.back_button.clicked.connect(lambda: self.navigator.emit(NavigatorPageCode.MAIN))

