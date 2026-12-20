from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QResizeEvent
from PySide6.QtWidgets import QLabel, QSizePolicy


class ScaledImageLabel(QLabel):
    """원본 비율을 유지하면서 라벨 크기에 맞춰 이미지를 줄여 보여 주는 라벨.

    QLabel에 픽스맵을 그대로 넣으면 원본 크기로 나와서 창보다 커지거나 잘린다.
    라벨 크기가 바뀔 때마다 그 크기에 맞춰 다시 줄인다. 원본보다 크게 늘리지는 않는다.
    """

    def __init__(self, pixmap: QPixmap):
        super().__init__()
        self._pixmap = pixmap
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # 이미지 크기가 레이아웃 크기를 정하지 않게 하고, 레이아웃이 남는 공간을 주는 대로 맞춘다.
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        self.setMinimumSize(1, 1)

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        # 화면 배율(125%, 150% 등)을 반영해 실제 픽셀 크기로 줄여야 흐릿하지 않다.
        ratio = self.devicePixelRatioF()
        target = self.size().boundedTo(self._pixmap.size()) * ratio
        scaled = self._pixmap.scaled(
            target,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        scaled.setDevicePixelRatio(ratio)
        self.setPixmap(scaled)
