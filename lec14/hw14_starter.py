import sys
from PyQt5.QtWidgets import (
    QApplication, QLabel, QPlainTextEdit, QProgressBar, QPushButton, QVBoxLayout,
    QWidget,
)


SAMPLE_TEXT = """Qt keeps the window responsive.
Workers send progress updates.
Signals carry results.
The GUI owns widgets.
Try the button during counting.
작업은 백그라운드에서 실행됩니다.
진행률은 신호로 전달됩니다.
완료 후 다시 실행할 수 있습니다.
Empty lines count as zero words.
Each space can separate words."""


# TODO: QThread를 상속하여 텍스트를 세는 작업 클래스를 정의합니다.


class startWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Homework 14. Responsive word counter")
        self.resize(620, 420)
        self.checks = 0
        self.worker = None

        self.editor = QPlainTextEdit(SAMPLE_TEXT)
        self.start_button = QPushButton("Count words")
        self.start_button.clicked.connect(self.start_count)
        self.check_button = QPushButton("Check UI (0)")
        self.check_button.clicked.connect(self.check_ui)
        self.progress = QProgressBar()
        self.progress.setValue(0)
        self.status_label = QLabel("Ready")

        layout = QVBoxLayout(self)
        layout.addWidget(self.editor)
        layout.addWidget(self.start_button)
        layout.addWidget(self.check_button)
        layout.addWidget(self.progress)
        layout.addWidget(self.status_label)

    def start_count(self):
        # TODO: 입력을 저장하고 작업을 만든 다음 신호를 연결하여 start()를 호출합니다.
        self.status_label.setText("Implement start_count() for the homework.")

    def check_ui(self):
        self.checks += 1
        self.check_button.setText(f"Check UI ({self.checks})")

    # TODO: 결과 처리, finished 정리, 실행 중 창 닫기를 구현합니다.


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = startWindow()
    window.show()
    sys.exit(app.exec())
