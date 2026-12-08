from pathlib import Path

from PySide6.QtCore import QObject, QRunnable, Signal

from micokit.core.velocity_copy_to_cc11 import copy_velocity_to_cc11


class _WorkerSignals(QObject):
    finished = Signal(Path)
    failed = Signal(None)


class Cc11CopyWorker(QRunnable):
    def __init__(self, file_path: Path) -> None:
        super().__init__()
        self.file_path = file_path
        self.signals = _WorkerSignals()

    def run(self) -> None:
        try:
            output = copy_velocity_to_cc11(self.file_path)
        except Exception as e:
            self.signals.failed.emit(str(e))
        else:
            self.signals.finished.emit(output)
