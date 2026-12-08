"""
import pytest
from PySide6.QtCore import Qt

from micokit.ui.main_window import MainWindow


@pytest.fixture
def window(qtbot):
    w = MainWindow()
    qtbot.addWidget(w)  # 테스트 종료 시 위젯 자동 정리
    return w


def test_initial_state(window):
    assert window.windowTitle() == "micokit"
    assert window.label.text() == "0"


def test_click_increment(window, qtbot):
    qtbot.mouseClick(window.increment_button, Qt.MouseButton.LeftButton)
    qtbot.mouseClick(window.increment_button, Qt.MouseButton.LeftButton)
    assert window.label.text() == "2"


def test_click_reset(window, qtbot):
    qtbot.mouseClick(window.increment_button, Qt.MouseButton.LeftButton)
    qtbot.mouseClick(window.reset_button, Qt.MouseButton.LeftButton)
    assert window.label.text() == "0"
"""
