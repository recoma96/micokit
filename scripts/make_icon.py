"""resources/icon.svg를 실행 파일용 assets/icon.ico로 변환한다.

사용법 (프로젝트 루트에서):
    uv run --with pillow python scripts/make_icon.py
"""

import io
import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PIL import Image
from PySide6.QtCore import QBuffer, QIODevice
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "src" / "micokit" / "resources" / "icon.svg"
ICO_PATH = ROOT / "assets" / "icon.ico"
SIZES = [16, 24, 32, 48, 64, 128, 256]  # 탐색기, 작업 표시줄 등에서 쓰는 크기


def render(icon: QIcon, size: int) -> Image.Image:
    """SVG를 지정 크기로 직접 렌더링한다 (큰 이미지를 줄이는 것보다 선명함)."""
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    icon.pixmap(size, size).save(buffer, "PNG")
    return Image.open(io.BytesIO(bytes(buffer.data()))).convert("RGBA")


def main() -> None:
    _app = QApplication([])
    icon = QIcon(str(SVG_PATH))
    images = [render(icon, size) for size in SIZES]

    ICO_PATH.parent.mkdir(exist_ok=True)
    largest = images[-1]
    largest.save(
        ICO_PATH,
        format="ICO",
        sizes=[(s, s) for s in SIZES],
        append_images=images[:-1],
    )
    print(f"생성 완료: {ICO_PATH}")


if __name__ == "__main__":
    main()
