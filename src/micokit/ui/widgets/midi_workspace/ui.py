from PySide6.QtWidgets import QVBoxLayout, QWidget

from micokit.ui.widgets.base import UiWidget


class UiMidiWorkspaceWidget(UiWidget):
    def setup_ui(self, widget: QWidget):
        self.main_layout = QVBoxLayout()

        widget.setLayout(self.main_layout)
