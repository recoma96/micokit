from PySide6.QtCore import QObject, QRunnable, Signal
from mido import MidiTrack

from micokit.core.processing.velocity_copy_to_cc11 import copy_velocity_to_cc11



class _VelocityCopyToCc11Signals(QObject):
    progress = Signal(int)      # 처리를 마친 트랙 수
    finished = Signal(object)   # dict[int, MidiTrack]: 트랙 인덱스 → 변환된 새 트랙
    failed = Signal(str)


class VelocityCopyToCc11Worker(QRunnable):
    """선택한 트랙들의 Velocity → CC11 복사를 스레드 풀에서 처리한다.

    원본 트랙은 읽기만 하고, 결과는 새 트랙으로 만들어 finished로 넘긴다.
    self.midi에 반영하는 일은 시그널을 받은 메인 스레드가 한다.
    """

    def __init__(self, tracks: dict[int, MidiTrack], cc11_min: int, cc11_max: int) -> None:
        super().__init__()
        self.tracks = tracks
        self.cc11_min = cc11_min
        self.cc11_max = cc11_max
        self.signals = _VelocityCopyToCc11Signals()

    def run(self) -> None:
        try:
            results: dict[int, MidiTrack] = {}
            for done, (index, track) in enumerate(self.tracks.items(), start=1):
                results[index] = copy_velocity_to_cc11(track, self.cc11_min, self.cc11_max)
                self.signals.progress.emit(done)
        except Exception as e:
            self.signals.failed.emit(f"Velocity → CC11 복사 중 오류가 발생했습니다.\n{e}")
        else:
            self.signals.finished.emit(results)
