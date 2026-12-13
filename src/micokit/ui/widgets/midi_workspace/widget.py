from PySide6.QtWidgets import QWidget
from mido import MidiFile

from micokit.ui.navigator import Navigator
from micokit.ui.widgets.midi_workspace.ui import UiMidiWorkspaceWidget


class MidiWorkspaceWidget(QWidget):
    """업로드한 미디파일의 메타데이터와 트랙 목록을 보여 주고, 전처리 작업을 수행하는 위젯"""

    def __init__(self, navigator: Navigator, midi: MidiFile) -> None:
        super().__init__()
        self.navigator = navigator
        self.midi = midi

        self.ui = UiMidiWorkspaceWidget(midi)
        self.ui.setup_ui(self)

        self._set_menu_actions()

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
        pass

    def _copy_velocity_to_c11(self):
        pass
