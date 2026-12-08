from pathlib import Path

from PySide6.QtCore import Qt, QThreadPool
from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QProgressDialog, QVBoxLayout, QWidget, QPushButton

from micokit.ui.navigator import Navigator, NavigatorPageCode
from micokit.ui.workers.velocity_copy_to_cc11 import Cc11CopyWorker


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
        self.back_button.setObjectName("backButton")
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
        self.file_path = None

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
        if self.file_path is None:
            return

        self._progress = QProgressDialog("변환 중입니다...", None, 0, 0, self)
        self._progress.setWindowTitle("작업 중")
        self._progress.setWindowModality(Qt.WindowModality.WindowModal)
        self._progress.setMinimumDuration(0)
        self._progress.show()

        self._worker = Cc11CopyWorker(self.file_path)
        self._worker.signals.finished.connect(self._on_finished)
        self._worker.signals.failed.connect(self._on_failed)
        QThreadPool.globalInstance().start(self._worker)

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
