from PySide6.QtWidgets import QWidget

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.about.ui import UiAboutWidget


class AboutWidget(QWidget):
    def __init__(self, navigator: Navigator):
        super().__init__()
        self.navigator = navigator

        self.ui = UiAboutWidget()
        self.ui.setup_ui(self)

        self._set_button_navigation()

    def _set_button_navigation(self):
        self.ui.back_button.clicked.connect(lambda: self.navigator.emit(MainWindowNavigatorCode.MAIN))
