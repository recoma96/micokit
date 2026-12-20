from importlib.resources import files

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from micokit.ui.widgets.base import UiWidget
from micokit.ui.widgets.main.scaled_image_label import ScaledImageLabel


class UiMainWindow(UiWidget):
    def setup_ui(self, widget: QWidget):
        self.layout = QVBoxLayout()

        self._set_title()
        self._set_main_image()
        self._set_description()
        self.midi_automation_button = QPushButton("미디파일 자동화 작업하러 가기")
        self.about_button = QPushButton("About")

        self.layout.addWidget(self.title_label)
        self.layout.addWidget(self.subtitle_label)
        self.layout.addWidget(self.main_image_label, stretch=1)     # 남는 공간은 이미지가 차지
        self.layout.addWidget(self.description_label)
        self.layout.addWidget(self.midi_automation_button)
        self.layout.addWidget(self.about_button)

        widget.setLayout(self.layout)

    def _set_title(self):
        # 앱 이름과, 이름이 어디서 왔는지 보여 주는 부제 (MIdi COmposition toolKIT)
        self.title_label = QLabel("Micokit")
        self.title_label.setObjectName("mainTitleLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.subtitle_label = QLabel("MIdi COmposition toolKIT")
        self.subtitle_label.setObjectName("mainSubtitleLabel")
        self.subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

    def _set_main_image(self):
        # 앱이 무엇을 하는지 보여 주는 그림 (악보 프로그램 → micokit → 작곡 프로그램)
        pixmap = QPixmap()
        pixmap.loadFromData(files("micokit").joinpath("resources/main.png").read_bytes())
        self.main_image_label = ScaledImageLabel(pixmap)

    def _set_description(self):
        self.description_label = QLabel(
            "micokit은 평소에 작곡을 하면서 미디파일 사용과 관련해 불편한 점을 해소하는 간단한 앱입니다.\n"
            "악보 프로그램에서 MIDI파일을 추출한 후 DAW로 임포트 할때 두 프로그램간 미디파일 해석 차이로 인해 "
            "누락되거나 불필요하게 추가되는 문제점을 확인하고 관련 기능을 개발해 불필요한 작업을 줄입니다."
        )
        self.description_label.setObjectName("mainDescriptionLabel")
        self.description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_label.setWordWrap(True)    # 창 폭에 맞춰 줄바꿈
