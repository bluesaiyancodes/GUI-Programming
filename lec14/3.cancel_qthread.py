import sys
import time
from PyQt5.QtCore import QThread, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import (
    QApplication, QLabel, QProgressBar, QPushButton, QVBoxLayout, QWidget,
)


class TaskThread(QThread):
    progress = pyqtSignal(int)
    outcome = pyqtSignal(str)

    def run(self):
        for step in range(1, 21):
            time.sleep(0.2)
            if self.isInterruptionRequested():
                self.outcome.emit("Cancelled")
                return
            self.progress.emit(step * 5)
        self.outcome.emit("Task complete")


class startWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("3. Cancel a QThread task")
        self.resize(540, 230)
        self.worker = None
        self.close_pending = False

        self.start_button = QPushButton("Start 4-second task")
        self.start_button.clicked.connect(self.start_task)
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.setEnabled(False)
        self.cancel_button.clicked.connect(self.cancel_task)
        self.progress = QProgressBar()
        self.progress.setValue(0)
        self.status_label = QLabel("Ready")

        layout = QVBoxLayout(self)
        layout.addWidget(self.start_button)
        layout.addWidget(self.cancel_button)
        layout.addWidget(self.progress)
        layout.addWidget(self.status_label)
        layout.addStretch()

    def start_task(self):
        if self.worker is not None:
            return
        self.start_button.setEnabled(False)
        self.cancel_button.setEnabled(True)
        self.progress.setValue(0)
        self.status_label.setText("Running")

        self.worker = TaskThread(self)
        self.worker.progress.connect(self.progress.setValue)
        self.worker.outcome.connect(self.show_outcome)
        self.worker.finished.connect(self.finish_task)
        self.worker.start()

    def cancel_task(self):
        if self.worker is not None and self.cancel_button.isEnabled():
            self.worker.requestInterruption()
            self.cancel_button.setEnabled(False)
            self.status_label.setText("Cancelling…")

    @pyqtSlot(str)
    def show_outcome(self, outcome):
        self.cancel_button.setEnabled(False)
        self.status_label.setText(outcome)

    @pyqtSlot()
    def finish_task(self):
        self.worker.deleteLater()
        self.worker = None
        self.cancel_button.setEnabled(False)
        self.start_button.setEnabled(True)
        if self.close_pending:
            self.close()

    def closeEvent(self, event):
        if self.worker is not None:
            self.close_pending = True
            self.cancel_task()
            event.ignore()
            return
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = startWindow()
    window.show()
    sys.exit(app.exec())
