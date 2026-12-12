from abc import ABC, abstractmethod

from PySide6.QtWidgets import QWidget


class UiWidget(ABC):
    @abstractmethod
    def setup_ui(self, widget: QWidget):
        pass
