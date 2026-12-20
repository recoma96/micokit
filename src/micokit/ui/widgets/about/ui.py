from importlib.resources import as_file, files

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit import app_info
from micokit.ui.widgets.about.open_source_licenses import OPEN_SOURCE_LICENSES
from micokit.ui.widgets.base import UiWidget

ICON_SIZE = 72


class UiAboutWidget(UiWidget):
    def setup_ui(self, widget: QWidget):
        self.layout = QVBoxLayout()

        self._set_app_info()
        self._set_open_source_licenses()
        self.layout.addStretch()

        self.back_button = QPushButton("뒤로")
        self.back_button.setObjectName("backButton")
        self.layout.addWidget(self.back_button)

        widget.setLayout(self.layout)

    def _set_app_info(self):
        self.icon_label = QLabel()
        with as_file(files("micokit").joinpath("resources/icon.svg")) as icon_path:
            icon = QIcon(str(icon_path))
            # 화면 배율에 맞춰 SVG를 그려야 고해상도 화면에서 흐리지 않다.
            self.icon_label.setPixmap(icon.pixmap(QSize(ICON_SIZE, ICON_SIZE), self.icon_label.devicePixelRatioF()))

        self.app_name_label = QLabel(app_info.APP_NAME)
        self.app_name_label.setObjectName("aboutAppNameLabel")

        self.app_full_name_label = QLabel(app_info.APP_FULL_NAME)
        self.app_full_name_label.setObjectName("aboutAppFullNameLabel")

        self.version_label = QLabel(f"버전 {app_info.VERSION}")
        self.summary_label = QLabel(app_info.SUMMARY)

        self.copyright_label = QLabel(
            f"© {app_info.COPYRIGHT_YEAR} {app_info.AUTHOR} · {app_info.LICENSE_NAME}"
        )
        self.copyright_label.setObjectName("aboutMutedLabel")

        # 링크를 누르면 기본 브라우저로 연다.
        self.issues_label = QLabel(f'문제 신고: <a href="{app_info.ISSUES_URL}">{app_info.ISSUES_URL}</a>')
        self.issues_label.setOpenExternalLinks(True)

        for label in (
            self.icon_label,
            self.app_name_label,
            self.app_full_name_label,
            self.version_label,
            self.summary_label,
            self.copyright_label,
            self.issues_label,
        ):
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.layout.addWidget(label)

    def _set_open_source_licenses(self):
        self.open_source_title_label = QLabel("오픈소스 라이선스")
        self.open_source_title_label.setObjectName("aboutSectionLabel")

        # 라이브러리 이름이 링크다. href에는 OPEN_SOURCE_LICENSES의 인덱스를 넣고,
        # 누르면 widget.py에서 linkActivated로 받아 전문 다이얼로그를 띄운다.
        rows = [
            f'<a href="{index}">{item.name}</a> — {item.license_name}'
            for index, item in enumerate(OPEN_SOURCE_LICENSES)
        ]
        self.open_source_licenses_label = QLabel("<br>".join(rows))

        for label in (self.open_source_title_label, self.open_source_licenses_label):
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.layout.addWidget(label)
