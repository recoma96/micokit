from enum import StrEnum

from PySide6.QtCore import QObject, Signal


class MainWindowNavigatorCode(StrEnum):
    MAIN = "main"
    MIDI_UPLOAD = "midi_upload"
    ABOUT = "about"



class Navigator(QObject):
    navigate_to = Signal(MainWindowNavigatorCode)

    def emit(self, widget_name: MainWindowNavigatorCode) -> None:
        self.navigate_to.emit(widget_name)
