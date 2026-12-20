from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QListWidget,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from micokit.ui.widgets.base import UiWidget

CC11_MIN = 0
CC11_MAX = 127


class UiVelocityCopyToCc11Dialog(UiWidget):
    def __init__(self, tracks: list[tuple[int, str | None]]):
        self.tracks = tracks    # (트랙 인덱스, 트랙명)

    def setup_ui(self, widget: QWidget):
        widget.setWindowTitle("Velocity → CC11 복사")
        widget.setMinimumWidth(400)

        self.main_layout = QVBoxLayout()
        widget.setLayout(self.main_layout)

        self._set_description()
        self._set_track_list()
        self._set_range_inputs()
        self._set_overwrite_warning()
        self._set_buttons()

    def _set_description(self):
        self.description_label = QLabel(
            "선택한 트랙의 노트 Velocity 값을 CC11(Expression)로 복사합니다.\n"
            "아래 복사 대상 트랙을 확인하고, CC11 값의 범위(최소~최대)를 지정해 주세요."
        )
        self.description_label.setWordWrap(True)
        self.main_layout.addWidget(self.description_label)

    def _set_track_list(self):
        self.track_list_title_label = QLabel("복사 대상 트랙")
        self.track_list_title_label.setObjectName("dialogSectionLabel")

        # 트랙이 많으면 목록 안에서 스크롤된다. 표시 전용이라 선택은 막는다.
        self.track_list = QListWidget()
        self.track_list.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.track_list.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.track_list.setMaximumHeight(160)
        for index, name in self.tracks:
            self.track_list.addItem(f"트랙 {index + 1}: {name or '(이름 없음)'}")

        self.main_layout.addWidget(self.track_list_title_label)
        self.main_layout.addWidget(self.track_list)

    def _set_range_inputs(self):
        self.range_title_label = QLabel("CC11 범위")
        self.range_title_label.setObjectName("dialogSectionLabel")

        # 스핀박스 자체 범위로 최소 >= 0, 최대 <= 127을 보장한다.
        self.cc11_min_input = QSpinBox()
        self.cc11_min_input.setRange(CC11_MIN, CC11_MAX)
        self.cc11_min_input.setValue(CC11_MIN)

        self.cc11_max_input = QSpinBox()
        self.cc11_max_input.setRange(CC11_MIN, CC11_MAX)
        self.cc11_max_input.setValue(CC11_MAX)

        self.range_form_layout = QFormLayout()
        self.range_form_layout.addRow(f"최소 ({CC11_MIN} 이상)", self.cc11_min_input)
        self.range_form_layout.addRow(f"최대 ({CC11_MAX} 이하)", self.cc11_max_input)

        # 최소 < 최대 조건을 어겼을 때 보여 줄 오류 문구.
        # 숨겨도 자리는 유지해서, 문구가 나타나고 사라질 때 다른 컴포넌트가 움직이지 않게 한다.
        self.range_error_label = QLabel("최소값은 최대값보다 작아야 합니다. (같거나 크면 안 됩니다)")
        self.range_error_label.setObjectName("dialogErrorLabel")
        self.range_error_label.setWordWrap(True)
        size_policy = self.range_error_label.sizePolicy()
        size_policy.setRetainSizeWhenHidden(True)
        self.range_error_label.setSizePolicy(size_policy)
        self.range_error_label.hide()

        self.main_layout.addWidget(self.range_title_label)
        self.main_layout.addLayout(self.range_form_layout)
        self.main_layout.addWidget(self.range_error_label)

    def _set_overwrite_warning(self):
        # 복사하면 기존 CC11이 모두 지워지므로, 버튼 바로 위에 항상 보이게 둔다.
        self.overwrite_warning_label = QLabel(
            "주의: 복사하면 대상 트랙에 있던 기존 CC11 정보는 모두 지워지고 새 값으로 덮어씁니다."
        )
        self.overwrite_warning_label.setObjectName("dialogWarningLabel")
        self.overwrite_warning_label.setWordWrap(True)

        self.main_layout.addWidget(self.overwrite_warning_label)

    def _set_buttons(self):
        self.button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        self.ok_button = self.button_box.button(QDialogButtonBox.StandardButton.Ok)
        self.ok_button.setText("복사")
        self.cancel_button = self.button_box.button(QDialogButtonBox.StandardButton.Cancel)
        self.cancel_button.setText("취소")
        self.cancel_button.setObjectName("backButton")      # 보조 버튼 스타일 재사용

        self.main_layout.addWidget(self.button_box)
