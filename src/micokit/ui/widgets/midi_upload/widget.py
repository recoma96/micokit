from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QVBoxLayout, QWidget, QPushButton

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.midi_upload.ui import UiMidiUploadWidget


class MidiUploadWidget(QWidget):
    """작업할 미디파일을 업로드하는 위젯"""

    def __init__(self, navigator: Navigator) -> None:
        super().__init__()
        self.navigator = navigator
        self.file_path: Path | None = None
        self.ui = UiMidiUploadWidget()
        self.ui.setup_ui(self)

        self._set_button_navigation()
        self.ui.file_layout_browse_button.clicked.connect(self._open_file_dialog)
        self.ui.file_layout_clear_button.clicked.connect(self._reset_file_path)

    def _reset_file_path(self):
        self.ui.file_layout_path_input.clear()
        self.file_path = None

    def _set_button_navigation(self):
        self.ui.back_button.clicked.connect(lambda: self.navigator.emit(MainWindowNavigatorCode.MAIN))

    def _open_file_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "파일 선택",                    # 파일 선택
            "G:\\내 드라이브\\음악작업\\미디파일\\wingchell-mach",                             # 시작 파일 루트
            "MIDI Files (*.mid *.midi)"     # 확장자 필터
        )
        if file_path:
            self.file_path = Path(file_path)
            self.ui.file_layout_path_input.setText(file_path)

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
