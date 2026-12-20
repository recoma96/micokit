from pathlib import Path

from PySide6.QtCore import QThreadPool, Signal
from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox, QWidget
from mido import MidiFile, MidiTrack

from micokit.core.midi_loader import ALLOWED_SUFFIXES
from micokit.core.midi_saver import save_midi
from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.workers.velocity_copy_to_cc11 import VelocityCopyToCc11Worker
from micokit.ui.widgets.midi_workspace.ui import UiMidiWorkspaceWidget
from micokit.ui.widgets.midi_workspace.velocity_copy_to_cc11_dialog.dialog import VelocityCopyToCc11Dialog


class MidiWorkspaceWidget(QWidget):
    """업로드한 미디파일의 메타데이터와 트랙 목록을 보여 주고, 전처리 작업을 수행하는 위젯"""

    # 저장 필요 상태가 바뀔 때 보낸다. True: 처리 작업으로 저장이 필요해짐, False: 저장해서 더 이상 필요 없음
    modified_changed = Signal(bool)

    def __init__(self, navigator: Navigator, midi: MidiFile) -> None:
        super().__init__()
        self.navigator = navigator
        self.midi = midi
        self.is_modified = False    # 저장하지 않은 변경 사항이 있는지. 바꿀 때는 _set_modified()를 쓴다.

        self._worker: VelocityCopyToCc11Worker | None = None

        self.ui = UiMidiWorkspaceWidget(midi)
        self.ui.setup_ui(self)

        self._set_menu_actions()
        self._set_track_selection()
        self.modified_changed.connect(self.ui.save_required_label.setVisible)

    def _set_modified(self, modified: bool):
        """저장 필요 상태를 바꾸고, 실제로 바뀌었을 때만 modified_changed를 보낸다."""
        if self.is_modified == modified:
            return
        self.is_modified = modified
        self.modified_changed.emit(modified)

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
        # 처리 작업으로 바뀐 내용이 없으면 저장할 필요가 없다.
        if not self.is_modified:
            return

        # 불러온 파일 경로에 그대로 덮어쓴다. 경로가 없으면 다른 이름으로 저장으로 넘긴다.
        if not self.midi.filename:
            self._save_as()
            return

        try:
            save_midi(self.midi, Path(self.midi.filename))
        except RuntimeError as e:
            QMessageBox.critical(self, "저장 실패", str(e))
            return

        self._set_modified(False)
        QMessageBox.information(self, "저장 완료", "저장했습니다.")

    def _save_as(self):
        # 변경 사항이 없어도 다른 파일로 복사해 둘 수 있으므로 is_modified와 관계없이 진행한다.
        path = self._select_save_path()
        if path is None:
            return

        # 다시 불러올 수 있도록 미디 확장자만 허용한다.
        if path.suffix.lower() not in ALLOWED_SUFFIXES:
            QMessageBox.warning(self, "저장할 수 없어요", "파일 확장자는 .mid 또는 .midi여야 합니다.")
            return

        try:
            save_midi(self.midi, path)
        except RuntimeError as e:
            QMessageBox.critical(self, "저장 실패", str(e))
            return

        # 이후 저장(Ctrl+S)은 새 파일에 한다.
        self.midi.filename = path
        self.ui.file_name_label.setText(path.name)
        self._set_modified(False)
        QMessageBox.information(self, "저장 완료", f"{path.name}(으)로 저장했습니다.")

    def _select_save_path(self) -> Path | None:
        """저장할 경로를 고르는 다이얼로그를 띄운다. 취소하면 None을 돌려준다.

        현재 파일 경로에서 시작하고, 확장자를 적지 않으면 .mid를 붙인다.
        같은 이름의 파일이 있으면 다이얼로그가 덮어쓸지 먼저 묻는다.
        """
        dialog = QFileDialog(self, "다른 이름으로 저장", str(self.midi.filename or ""), "MIDI Files (*.mid *.midi)")
        dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
        dialog.setDefaultSuffix("mid")
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return None
        return Path(dialog.selectedFiles()[0])

    def confirm_close(self) -> bool:
        """작업 공간을 닫아도 되는지 확인한다. 닫아도 되면 True.

        메뉴의 닫기와 창의 X 버튼(MainWindow.closeEvent) 양쪽에서 쓴다.
        저장하지 않은 변경 사항이 없으면 묻지 않고 True를 돌려준다.
        """
        if not self.is_modified:
            return True

        # 표준 버튼 문구는 영어로 나오므로 직접 한글로 바꾼다.
        box = QMessageBox(
            QMessageBox.Icon.Question,
            "저장 확인",
            "변경 사항을 저장하고 나가시겠습니까?",
            QMessageBox.StandardButton.Save
            | QMessageBox.StandardButton.Discard
            | QMessageBox.StandardButton.Cancel,
            self,
        )
        box.button(QMessageBox.StandardButton.Save).setText("저장")
        box.button(QMessageBox.StandardButton.Discard).setText("저장 안 함")
        box.button(QMessageBox.StandardButton.Cancel).setText("취소")
        box.exec()

        # Esc나 창의 X로 닫으면 취소 버튼을 누른 것으로 처리된다.
        answer = box.standardButton(box.clickedButton())
        if answer == QMessageBox.StandardButton.Save:
            self._save()
            return not self.is_modified     # 저장에 실패하거나 취소하면 닫지 않는다
        return answer == QMessageBox.StandardButton.Discard

    def _close(self):
        if self.confirm_close():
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
        self._set_modified(True)
        QMessageBox.information(self, "복사 완료", f"트랙 {len(results)}개에 Velocity → CC11 복사를 완료했습니다.")

    def _on_velocity_copy_to_cc11_failed(self, message: str):
        self._close_progress()
        QMessageBox.critical(self, "복사 실패", message)
