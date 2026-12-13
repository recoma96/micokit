from PySide6.QtWidgets import QDialog, QWidget
from mido import MidiFile

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.midi_workspace.ui import UiMidiWorkspaceWidget
from micokit.ui.widgets.midi_workspace.velocity_copy_to_cc11_dialog.dialog import VelocityCopyToCc11Dialog


class MidiWorkspaceWidget(QWidget):
    """업로드한 미디파일의 메타데이터와 트랙 목록을 보여 주고, 전처리 작업을 수행하는 위젯"""

    def __init__(self, navigator: Navigator, midi: MidiFile) -> None:
        super().__init__()
        self.navigator = navigator
        self.midi = midi

        self.ui = UiMidiWorkspaceWidget(midi)
        self.ui.setup_ui(self)

        self._set_menu_actions()
        self._set_track_selection()

    def _set_track_selection(self):
        for checkbox in self.ui.track_checkboxes:
            checkbox.toggled.connect(self._update_track_actions)

    def _selected_track_indexes(self) -> list[int]:
        return [index for index, checkbox in enumerate(self.ui.track_checkboxes) if checkbox.isChecked()]

    def _update_track_actions(self):
        # 선택된 트랙이 1개 이상일 때만 트랙 단위 작업을 활성화
        has_selection = len(self._selected_track_indexes()) > 0
        self.ui.copy_velocity_to_cc11_action.setEnabled(has_selection)

    def _set_menu_actions(self):
        self.ui.save_action.triggered.connect(self._save)
        self.ui.save_as_action.triggered.connect(self._save_as)
        self.ui.close_action.triggered.connect(self._close)
        self.ui.copy_velocity_to_cc11_action.triggered.connect(self._copy_velocity_to_c11)

    def _save(self):
        pass

    def _save_as(self):
        pass

    def _close(self):
        # TODO: CC11 복사 등으로 변경 사항이 생긴 뒤 저장하지 않았다면,
        #       나가기 전에 "저장하고 나가시겠습니까?" 다이얼로그를 띄워야 한다.
        self.navigator.emit(MainWindowNavigatorCode.MAIN)

    def _copy_velocity_to_c11(self):
        tracks = [(index, self.ui.track_names[index]) for index in self._selected_track_indexes()]
        dialog = VelocityCopyToCc11Dialog(tracks, self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        cc11_min, cc11_max = dialog.cc11_range()
        # TODO: 다음 단계에서 선택한 트랙에 Velocity → CC11 복사 처리
