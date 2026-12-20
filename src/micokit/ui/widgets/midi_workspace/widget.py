from PySide6.QtCore import QThreadPool
from PySide6.QtWidgets import QDialog, QMessageBox, QWidget
from mido import MidiFile, MidiTrack

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.workers.velocity_copy_to_cc11 import VelocityCopyToCc11Worker
from micokit.ui.widgets.midi_workspace.ui import UiMidiWorkspaceWidget
from micokit.ui.widgets.midi_workspace.velocity_copy_to_cc11_dialog.dialog import VelocityCopyToCc11Dialog


class MidiWorkspaceWidget(QWidget):
    """업로드한 미디파일의 메타데이터와 트랙 목록을 보여 주고, 전처리 작업을 수행하는 위젯"""

    def __init__(self, navigator: Navigator, midi: MidiFile) -> None:
        super().__init__()
        self.navigator = navigator
        self.midi = midi
        self.is_modified = False    # 저장하지 않은 변경 사항이 있는지 (나가기 전 저장 확인에 사용 예정)

        self._worker: VelocityCopyToCc11Worker | None = None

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
        target_tracks = {index: self.midi.tracks[index] for index, _ in tracks}

        # 처리 중에는 모달 진행 다이얼로그로 다른 조작(체크박스, 메뉴, 닫기)을 막는다.
        self.ui.set_velocity_copy_to_cc11_progress(self, len(target_tracks))
        self.ui.velocity_copy_to_cc11_progress.show()

        self._start_velocity_copy_to_cc11_worker(target_tracks, cc11_min, cc11_max)

    def _start_velocity_copy_to_cc11_worker(self, target_tracks: dict[int, MidiTrack], cc11_min: int, cc11_max: int):
        self._worker = VelocityCopyToCc11Worker(target_tracks, cc11_min, cc11_max)
        self._worker.signals.progress.connect(self.ui.velocity_copy_to_cc11_progress.setValue)
        self._worker.signals.finished.connect(self._on_velocity_copy_to_cc11_finished)
        self._worker.signals.failed.connect(self._on_velocity_copy_to_cc11_failed)
        QThreadPool.globalInstance().start(self._worker)

    def _close_progress(self):
        self.ui.velocity_copy_to_cc11_progress.close()
        self._worker = None

    def _on_velocity_copy_to_cc11_finished(self, results: dict[int, MidiTrack]):
        self._close_progress()
        for index, track in results.items():
            self.midi.tracks[index] = track
        self.is_modified = True
        QMessageBox.information(self, "복사 완료", f"트랙 {len(results)}개에 Velocity → CC11 복사를 완료했습니다.")

    def _on_velocity_copy_to_cc11_failed(self, message: str):
        self._close_progress()
        QMessageBox.critical(self, "복사 실패", message)
