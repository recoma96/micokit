from PySide6.QtWidgets import (
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from micokit.core.counter import Counter


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("micokit")
        self.counter = Counter()

        self.label = QLabel("0")
        self.increment_button = QPushButton("Increment")
        self.reset_button = QPushButton("Reset")

        self.increment_button.clicked.connect(self._on_increment)
        self.reset_button.clicked.connect(self._on_reset)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.increment_button)
        layout.addWidget(self.reset_button)

        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)

    def _on_increment(self) -> None:
        self.label.setText(str(self.counter.increment()))

    def _on_reset(self) -> None:
        self.counter.reset()
        self.label.setText("0")
