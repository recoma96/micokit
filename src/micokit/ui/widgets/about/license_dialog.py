from importlib.resources import files

from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QPlainTextEdit, QVBoxLayout, QWidget

from micokit.ui.widgets.about.open_source_licenses import OpenSourceLicense


class LicenseDialog(QDialog):
    """라이브러리의 라이선스 전문을 보여 주는 다이얼로그"""

    def __init__(self, license: OpenSourceLicense, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle(f"{license.name} - {license.license_name}")
        self.resize(640, 520)

        text_view = QPlainTextEdit(self._read_license_text(license))
        text_view.setReadOnly(True)
        # 라이선스 전문은 고정폭 글꼴 기준으로 줄을 맞춰 쓰여 있다.
        text_view.setFont(QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont))

        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        button_box.button(QDialogButtonBox.StandardButton.Close).setText("닫기")
        button_box.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addWidget(text_view)
        layout.addWidget(button_box)

    @staticmethod
    def _read_license_text(license: OpenSourceLicense) -> str:
        license_dir = files("micokit").joinpath("resources/licenses")
        texts = [license_dir.joinpath(name).read_text(encoding="utf-8") for name in license.files]
        return ("\n\n" + "=" * 72 + "\n\n").join(texts)
