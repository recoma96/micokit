from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit.ui.widgets.base import UiWidget


class UiMainWindow(UiWidget):
    def setup_ui(self, widget: QWidget):
        self.layout = QVBoxLayout()

        self.title_label = QLabel("Micokit")
        self.midi_automation_button = QPushButton("미디파일 자동화 작업하러 가기")
        self.about_button = QPushButton("About")

        self.layout.addWidget(self.title_label)
        self.layout.addWidget(self.midi_automation_button)
        self.layout.addWidget(self.about_button)

        widget.setLayout(self.layout)
