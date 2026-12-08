from enum import StrEnum

from PySide6.QtCore import QObject, Signal


class NavigatorPageCode(StrEnum):
    MAIN = "main"
    C11_COPY_VELOCITY = "c11_copy_velocity"
    ABOUT = "about"



class Navigator(QObject):
    navigate_to = Signal(NavigatorPageCode)

    def emit(self, page_name: NavigatorPageCode) -> None:
        self.navigate_to.emit(page_name)
