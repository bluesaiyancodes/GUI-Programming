import sys
import time
from PyQt5.QtCore import QThread, QTimer, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import (
    QApplication, QLabel, QProgressBar, QPushButton, QVBoxLayout, QWidget,
)


class TaskThread(QThread):
    progress = pyqtSignal(int)

    def run(self):
        # start()가 이 메서드를 작업 스레드에서 실행합니다.
        for step in range(1, 6):
            time.sleep(0.6)
            self.progress.emit(step * 20)


class startWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("2. Work on a QThread")
        self.resize(540, 270)
        self.ticks = 0
        self.checks = 0
        self.worker = None

        self.start_button = QPushButton("Start 3-second task")
        self.start_button.clicked.connect(self.start_task)
        self.check_button = QPushButton("Check UI (0)")
        self.check_button.clicked.connect(self.check_ui)
        self.progress = QProgressBar()
        self.progress.setValue(0)
        self.timer_label = QLabel("GUI timer: 0")
        self.status_label = QLabel("Ready")

        layout = QVBoxLayout(self)
        layout.addWidget(self.start_button)
        layout.addWidget(self.check_button)
        layout.addWidget(self.progress)
        layout.addWidget(self.timer_label)
        layout.addWidget(self.status_label)
        layout.addStretch()

        timer = QTimer(self)
        timer.timeout.connect(self.update_timer)
        timer.start(200)

    def start_task(self):
        if self.worker is not None:
            return
        self.start_button.setEnabled(False)
        self.progress.setValue(0)
        self.status_label.setText("Running on a worker thread")

        self.worker = TaskThread(self)
        self.worker.progress.connect(self.progress.setValue)
        self.worker.finished.connect(self.finish_task)
        self.worker.start()

    @pyqtSlot()
    def finish_task(self):
        self.worker.deleteLater()
        self.worker = None
        self.status_label.setText("Task complete")
        self.start_button.setEnabled(True)

    def closeEvent(self, event):
        # 시작과 정리 사이에는 작업 스레드의 수명을 유지합니다.
        if self.worker is not None:
            self.status_label.setText("Task running. Close after it completes.")
            event.ignore()
            return
        super().closeEvent(event)

    def check_ui(self):
        self.checks += 1
        self.check_button.setText(f"Check UI ({self.checks})")

    def update_timer(self):
        self.ticks += 1
        self.timer_label.setText(f"GUI timer: {self.ticks}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = startWindow()
    window.show()
    sys.exit(app.exec())
