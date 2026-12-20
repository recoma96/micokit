from pathlib import Path

from PySide6.QtWidgets import (
    QCheckBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMenuBar,
    QProgressDialog,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QKeySequence
from mido import MetaMessage, MidiFile, MidiTrack

from micokit.ui.widgets.base import UiWidget


class UiMidiWorkspaceWidget(UiWidget):
    midi: MidiFile

    def __init__(self, midi: MidiFile):
        self.midi = midi

    def setup_ui(self, widget: QWidget):
        self.main_layout = QVBoxLayout()
        widget.setLayout(self.main_layout)
        self._set_menu_bar(widget)
        self._set_header()
        self._set_track_list()

        self.velocity_copy_to_cc11_progress: QProgressDialog | None = None

    def set_velocity_copy_to_cc11_progress(self, widget: QWidget, track_count: int):
        # 복사할 트랙 수가 매번 다르므로, 다이얼로그는 한 번만 만들고 범위와 값은 매번 다시 설정한다.
        if self.velocity_copy_to_cc11_progress is None:
            self.velocity_copy_to_cc11_progress = QProgressDialog("Velocity → CC11 복사 중입니다...", None, 0, track_count, widget)
            self.velocity_copy_to_cc11_progress.setWindowTitle("Velocity → CC11 복사")
            self.velocity_copy_to_cc11_progress.setWindowModality(Qt.WindowModality.WindowModal)
            self.velocity_copy_to_cc11_progress.setMinimumDuration(0)

        self.velocity_copy_to_cc11_progress.setRange(0, track_count)
        self.velocity_copy_to_cc11_progress.setValue(0)

    def _set_menu_bar(self, widget: QWidget):
        self.menu_bar = QMenuBar()
        self.main_layout.setMenuBar(self.menu_bar)
        self._set_file_section(widget)
        self._set_tool_section(widget)

    def _set_file_section(self, widget: QWidget):
        self.file_menu = self.menu_bar.addMenu("파일(&F)")

        self.save_action = QAction("저장(&S)", widget)
        self.save_action.setShortcut(QKeySequence.StandardKey.Save)
        self.save_as_action = QAction("다른 이름으로 저장(&A)", widget)
        self.save_as_action.setShortcut(QKeySequence.StandardKey.SaveAs)
        self.close_action = QAction("닫기(&C)", widget)

        self.file_menu.addAction(self.save_action)
        self.file_menu.addAction(self.save_as_action)
        self.file_menu.addAction(self.close_action)

    def _set_tool_section(self, widget: QWidget):
        self.tool_menu = self.menu_bar.addMenu("도구(&T)")
        
        self.copy_velocity_to_cc11_action = QAction("Velocity → CC11 복사", widget)
        self.copy_velocity_to_cc11_action.setDisabled(True)    # 트랙을 1개 이상 선택하면 활성화
        
        self.tool_menu.addAction(self.copy_velocity_to_cc11_action)

    def _set_header(self):
        """[파일명 ............ 저장 필요] 한 줄"""
        file_name = Path(self.midi.filename).name if self.midi.filename else "(이름 없는 파일)"
        self.file_name_label = QLabel(file_name)
        self.file_name_label.setObjectName("midiFileNameLabel")

        # 저장하지 않은 변경 사항이 있을 때만 보인다.
        self.save_required_label = QLabel("저장 필요")
        self.save_required_label.setObjectName("saveRequiredLabel")
        self.save_required_label.hide()

        self.header_layout = QHBoxLayout()
        self.header_layout.addWidget(self.file_name_label)
        self.header_layout.addStretch()
        self.header_layout.addWidget(self.save_required_label)
        self.main_layout.addLayout(self.header_layout)

    def _set_track_list(self):
        # 스크롤 영역 안에 트랙 목록 컨테이너를 넣는다. 창 높이를 넘으면 세로 스크롤이 생긴다.
        self.track_scroll_area = QScrollArea()
        self.track_scroll_area.setObjectName("trackScrollArea")
        self.track_scroll_area.setWidgetResizable(True)     # 컨테이너 폭을 스크롤 영역 폭에 맞춤
        self.track_scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        self.track_list_container = QWidget()
        self.track_list_container.setObjectName("trackListContainer")
        self.track_list_layout = QVBoxLayout(self.track_list_container)
        self.track_list_layout.setContentsMargins(0, 0, 0, 0)

        # 트랙 선택 체크박스. 인덱스가 self.midi.tracks의 인덱스와 같다.
        self.track_checkboxes: list[QCheckBox] = []
        self.track_names: list[str | None] = []              # 디코딩한 트랙명. 인덱스는 위와 같다.
        for index, track in enumerate(self.midi.tracks):
            self.track_list_layout.addLayout(self._create_track_row(index, track))
        self.track_list_layout.addStretch()                 # 트랙이 적을 때 항목을 위쪽으로 모음

        self.track_scroll_area.setWidget(self.track_list_container)
        self.main_layout.addWidget(self.track_scroll_area)

    def _create_track_row(self, index: int, track: MidiTrack) -> QHBoxLayout:
        """[체크박스][트랙 카드] 한 줄"""
        checkbox = QCheckBox()
        self.track_checkboxes.append(checkbox)

        row = QHBoxLayout()
        row.addWidget(checkbox)
        row.addWidget(self._create_track_item(index, track), stretch=1)
        return row

    def _create_track_item(self, index: int, track: MidiTrack) -> QFrame:
        track_name = self._read_track_name(track)
        self.track_names.append(track_name)

        item = QFrame()
        item.setObjectName("trackItem")
        layout = QVBoxLayout(item)

        name_label = QLabel(f"트랙 {index + 1}: {track_name or '(이름 없음)'}")
        name_label.setObjectName("trackNameLabel")

        layout.addWidget(name_label)
        return item

    @classmethod
    def _read_track_name(cls, track: MidiTrack) -> str | None:
        """MetaMessage만 골라 첫 번째 track_name을 읽는다"""
        for message in track:
            if isinstance(message, MetaMessage) and message.type == "track_name":
                return cls._decode_meta_text(message.name)
        return None

    @staticmethod
    def _decode_meta_text(text: str) -> str:
        """mido가 latin1로 읽은 메타 텍스트를 원래 바이트로 되돌려 UTF-8, CP949 순으로 다시 디코딩한다"""
        try:
            raw = text.encode("latin1")
        except UnicodeEncodeError:
            return text
        for encoding in ("utf-8", "cp949"):
            try:
                return raw.decode(encoding)
            except UnicodeDecodeError:
                continue
        return text
