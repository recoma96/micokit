from enum import StrEnum

from PySide6.QtCore import QObject, Signal


class MainPageNavigatorPageCode(StrEnum):
    MAIN = "main"
    MIDI_UPLOAD = "midi_upload"
    ABOUT = "about"



class Navigator(QObject):
    navigate_to = Signal(MainPageNavigatorPageCode)

    def emit(self, page_name: MainPageNavigatorPageCode) -> None:
        self.navigate_to.emit(page_name)
