from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QMessageBox, QWidget
from PySide6.QtCore import Signal
from mido import MidiFile

from micokit.core.midi_loader import load_midi
from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.midi_upload.ui import UiMidiUploadWidget


class MidiUploadWidget(QWidget):
    """작업할 미디파일을 업로드하는 위젯"""
    midi_upload_success_signal = Signal(MidiFile)
    

    def __init__(self, navigator: Navigator) -> None:
        super().__init__()
        self.navigator = navigator
        self.file_path: Path | None = None
        self.ui = UiMidiUploadWidget()
        self.ui.setup_ui(self)

        self._set_button_navigation()
        self.ui.file_layout_browse_button.clicked.connect(self._open_file_dialog)
        self.ui.file_layout_clear_button.clicked.connect(self._reset_file_path)
        self.ui.upload_button.clicked.connect(self._upload)

    def _reset_file_path(self):
        self.ui.file_layout_path_input.clear()
        self.ui.upload_button.setDisabled(True)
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
            self.ui.upload_button.setDisabled(False)

    def _upload(self):
        if self.file_path is None:
            QMessageBox.warning(self, "파일이 없어요", "업로드할 미디 파일을 선택해 주세요")
            return

        self.ui.set_uploading_progress(self)
        self.ui.uploading_progress.show()

        try:
            midi = load_midi(self.file_path)
        except (TypeError, FileNotFoundError, RuntimeError) as e:
            err_msg = str(e)
            QMessageBox.warning(self, "업로드 실패!", err_msg)
            return
        else:
            self.midi_upload_success_signal.emit(midi)
        finally:
            self.ui.uploading_progress.close()
