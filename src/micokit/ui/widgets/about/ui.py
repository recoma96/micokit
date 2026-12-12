from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit.ui.widgets.base import UiWidget


class UiAboutWidget(UiWidget):
    def setup_ui(self, widget: QWidget):
        self.layout = QVBoxLayout()

        self.title_label = QLabel("micokit is a MIDI utility tool.")
        self.back_button = QPushButton("뒤로")
        self.back_button.setObjectName("backButton")

        self.layout.addWidget(self.title_label)
        self.layout.addWidget(self.back_button)

        widget.setLayout(self.layout)
