from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QVBoxLayout, QWidget, QPushButton

from micokit.ui.navigator import Navigator, MainPageNavigatorPageCode


class MidiUploadPage(QWidget):
    """작업할 미디파일을 업로드하는 페이지"""

    def __init__(self, navigator: Navigator) -> None:
        super().__init__()
        self.navigator = navigator
        self.file_path: Path | None = None

        self.setWindowTitle("미디파일 업로드")

        self.main_layout = QVBoxLayout()
        self.file_layout = QHBoxLayout()

        self.file_layout_path_input = QLineEdit()
        self.file_layout_path_input.setPlaceholderText("업로드할 미디파일을 선택하세요.")
        self.file_layout_path_input.setReadOnly(True)

        self.file_layout_browse_button = QPushButton("파일 첨부")
        self.file_layout_clear_button = QPushButton("초기화")

        self.title_label = QLabel("작업할 미디파일을 업로드하세요.")
        self.back_button = QPushButton("뒤로가기")
        self.back_button.setObjectName("backButton")

        self.file_layout.addWidget(self.file_layout_path_input)
        self.file_layout.addWidget(self.file_layout_browse_button)
        self.file_layout.addWidget(self.file_layout_clear_button)

        self.main_layout.addWidget(self.title_label)
        self.main_layout.addLayout(self.file_layout)
        self.main_layout.addWidget(self.back_button)

        self.setLayout(self.main_layout)

        self._set_button_navigation()
        self.file_layout_browse_button.clicked.connect(self._open_file_dialog)
        self.file_layout_clear_button.clicked.connect(self._reset_file_path)

    def _reset_file_path(self):
        self.file_layout_path_input.clear()
        self.file_path = None

    def _set_button_navigation(self):
        self.back_button.clicked.connect(lambda: self.navigator.emit(MainPageNavigatorPageCode.MAIN))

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

    def _close_progress(self) -> None:
        if self._progress is not None:
            self._progress.close()
            self._progress = None
        self._worker = None

    def _on_finished(self, output_path: Path) -> None:
        self._close_progress()
        QMessageBox.information(self, "완료 ", f"변환이 완료되었습니다.\n{output_path}")

    def _on_failed(self, message: str) -> None:
        self._close_progress()
        QMessageBox.critical(self, "오류", f"변환에 실패했습니다.\n{message}")
