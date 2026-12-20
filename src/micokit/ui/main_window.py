from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QMainWindow,
    QStackedWidget,
)
from mido import MidiFile

from micokit.ui.navigator import Navigator, MainWindowNavigatorCode
from micokit.ui.widgets.about.widget import AboutWidget
from micokit.ui.widgets.midi_upload.widget import MidiUploadWidget
from micokit.ui.widgets.main.widget import MainWidget
from micokit.ui.widgets.midi_workspace.widget import MidiWorkspaceWidget


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("micokit")
        self.resize(800, 600)

        self.midi_workspace: MidiWorkspaceWidget | None = None
        self._set_widget_navigation()
        self._set_extension_signal_controls()

    def _set_widget_navigation(self):
        self.navigator = Navigator()

        # 스택 및 하위 위젯 구성
        self.stack = QStackedWidget()
        self.widgets = {
            MainWindowNavigatorCode.MAIN: MainWidget(self.navigator),
            MainWindowNavigatorCode.MIDI_UPLOAD: MidiUploadWidget(self.navigator),
            MainWindowNavigatorCode.ABOUT: AboutWidget(self.navigator),
        }

        for widget in self.widgets.values():
            self.stack.addWidget(widget)

        self.setCentralWidget(self.stack)

        self.navigator.navigate_to.connect(self._navigate)

    def _navigate(self, widget_name: MainWindowNavigatorCode):
        self.stack.setCurrentWidget(self.widgets[widget_name])
        self._close_midi_workspace()    # 고정 화면으로 이동하면 작업 공간은 정리

    def _set_extension_signal_controls(self):
        upload_widget: MidiUploadWidget = self.widgets[MainWindowNavigatorCode.MIDI_UPLOAD]
        upload_widget.midi_upload_success_signal.connect(self._midi_upload_success_signal_handler)

    def _midi_upload_success_signal_handler(self, midi: MidiFile):
        self._close_midi_workspace()     # 남아 있는 이전 작업 공간 정리
        self.midi_workspace = MidiWorkspaceWidget(self.navigator, midi)
        self.stack.addWidget(self.midi_workspace)
        self.stack.setCurrentWidget(self.midi_workspace)

    def closeEvent(self, event: QCloseEvent):
        # 창의 X 버튼으로 앱을 끌 때, 저장하지 않은 작업 공간이 있으면 먼저 확인한다.
        if self.midi_workspace is not None and not self.midi_workspace.confirm_close():
            event.ignore()      # 앱 종료 취소
            return
        event.accept()

    def _close_midi_workspace(self):
        if self.midi_workspace is None:
            return

        self.stack.removeWidget(self.midi_workspace)
        self.midi_workspace.deleteLater()   # 파이썬 객체는 그저 C++ 객체를 가리키기 때문에 None 가지고는 안되고 해당 함수를 사용해야 함
        self.midi_workspace = None
