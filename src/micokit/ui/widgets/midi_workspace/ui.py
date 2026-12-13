from PySide6.QtWidgets import QMenuBar, QVBoxLayout, QWidget
from PySide6.QtGui import QAction, QKeySequence
from mido import MidiFile

from micokit.ui.widgets.base import UiWidget


class UiMidiWorkspaceWidget(UiWidget):
    midi: MidiFile

    def __init__(self, midi: MidiFile):
        self.midi = midi

    def setup_ui(self, widget: QWidget):
        self.main_layout = QVBoxLayout()
        widget.setLayout(self.main_layout)
        self._set_menu_bar(widget)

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
        
        self.tool_menu.addAction(self.copy_velocity_to_cc11_action)

