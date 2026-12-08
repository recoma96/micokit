from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QLabel, QLineEdit, QVBoxLayout, QWidget, QPushButton

from micokit.ui.navigator import Navigator, NavigatorPageCode


class C11CopyVelocityPage(QWidget):
    def __init__(self, navigator: Navigator) -> None:
        super().__init__()
        self.navigator = navigator
        self.file_path: Path | None = None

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
        self.copy_button = QPushButton("복사 시작")
        self.copy_button.setDisabled(True)

        self.file_layout.addWidget(self.file_layout_path_input)
        self.file_layout.addWidget(self.file_layout_browse_button)
        self.file_layout.addWidget(self.file_layout_clear_button)

        self.main_layout.addWidget(self.title_label)
        self.main_layout.addLayout(self.file_layout)
        self.main_layout.addWidget(self.copy_button)
        self.main_layout.addWidget(self.back_button)

        self.setLayout(self.main_layout)

        self._set_button_navigation()
        self.file_layout_browse_button.clicked.connect(self._open_file_dialog)
        self.file_layout_clear_button.clicked.connect(self._reset_file_path)
        self.copy_button.clicked.connect(self._on_run)

    def _reset_file_path(self):
        self.file_layout_path_input.clear()
        self.copy_button.setDisabled(True)

    def _set_button_navigation(self):
        self.back_button.clicked.connect(lambda: self.navigator.emit(NavigatorPageCode.MAIN))

    def _open_file_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "파일 선택",                    # 파일 선택
            "G:\\내 드라이브\\음악작업\\미디파일\\wingchell-mach",                             # 시작 파일 루트
            "MIDI Files (*.mid *.midi)"     # 확장자 필터
        )
        if file_path:
            self.file_path = Path(file_path)
            self.file_layout_path_input.setText(file_path)
            self.copy_button.setDisabled(False)

    def _on_run(self):
        pass
