from PySide6.QtWidgets import QWidget

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.about.license_dialog import LicenseDialog
from micokit.ui.widgets.about.open_source_licenses import OPEN_SOURCE_LICENSES
from micokit.ui.widgets.about.ui import UiAboutWidget


class AboutWidget(QWidget):
    def __init__(self, navigator: Navigator):
        super().__init__()
        self.navigator = navigator

        self.ui = UiAboutWidget()
        self.ui.setup_ui(self)

        self._set_button_navigation()
        self.ui.open_source_licenses_label.linkActivated.connect(self._show_license)

    def _set_button_navigation(self):
        self.ui.back_button.clicked.connect(lambda: self.navigator.emit(MainWindowNavigatorCode.MAIN))

    def _show_license(self, link: str):
        # link는 ui.py에서 href에 넣은 OPEN_SOURCE_LICENSES 인덱스다.
        LicenseDialog(OPEN_SOURCE_LICENSES[int(link)], self).exec()
