from PySide6.QtWidgets import QDialog, QWidget

from micokit.ui.widgets.midi_workspace.velocity_copy_to_cc11_dialog.ui import UiVelocityCopyToCc11Dialog


class VelocityCopyToCc11Dialog(QDialog):
    """Velocity → CC11 복사 전에 대상 트랙을 보여 주고 CC11 범위를 입력받는 다이얼로그"""

    def __init__(self, tracks: list[tuple[int, str | None]], parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.ui = UiVelocityCopyToCc11Dialog(tracks)
        self.ui.setup_ui(self)

        self.ui.button_box.accepted.connect(self.accept)
        self.ui.button_box.rejected.connect(self.reject)
        self.ui.cc11_min_input.valueChanged.connect(self._validate_range)
        self.ui.cc11_max_input.valueChanged.connect(self._validate_range)
        self._validate_range()

    def cc11_range(self) -> tuple[int, int]:
        """입력한 (최소, 최대). 다이얼로그가 Accepted로 닫힌 뒤에 읽는다."""
        return self.ui.cc11_min_input.value(), self.ui.cc11_max_input.value()

    def _validate_range(self):
        # 0 이상 / 127 이하는 스핀박스 범위가 막아 주므로, 여기서는 최소 < 최대만 검사한다.
        cc11_min, cc11_max = self.cc11_range()
        is_valid = cc11_min < cc11_max

        self.ui.range_error_label.setVisible(not is_valid)
        self.ui.ok_button.setEnabled(is_valid)
