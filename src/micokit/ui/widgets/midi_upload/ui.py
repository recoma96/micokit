from PySide6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QProgressDialog, QVBoxLayout, QWidget, QPushButton
from PySide6.QtCore import Qt

from micokit.ui.widgets.base import UiWidget


class UiMidiUploadWidget(UiWidget):
    def setup_ui(self, widget: QWidget):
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

        self.upload_button = QPushButton("업로드")
        self.upload_button.setDisabled(True)

        self.file_layout.addWidget(self.file_layout_path_input)
        self.file_layout.addWidget(self.file_layout_browse_button)
        self.file_layout.addWidget(self.file_layout_clear_button)

        self.main_layout.addWidget(self.title_label)
        self.main_layout.addLayout(self.file_layout)
        self.main_layout.addWidget(self.upload_button)
        self.main_layout.addWidget(self.back_button)

        widget.setLayout(self.main_layout)

        self.uploading_progress: QProgressDialog | None = None

    def set_uploading_progress(self, widget: QWidget):
        if self.uploading_progress is not None:
            return

        self.uploading_progress = QProgressDialog("업로드 중입니다...", None, 0, 0, widget)
        self.uploading_progress.setWindowTitle("업로드")
        self.uploading_progress.setWindowModality(Qt.WindowModality.WindowModal)
        self.uploading_progress.setMinimumDuration(2)
