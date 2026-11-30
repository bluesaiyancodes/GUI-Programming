import sys
import time
from PyQt5.QtCore import QObject, QRunnable, QThreadPool, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import (
    QApplication, QLabel, QListWidget, QPushButton, QVBoxLayout, QWidget,
)


class TaskSignals(QObject):
    started = pyqtSignal(str)
    completed = pyqtSignal(str)


class Task(QRunnable):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.signals = TaskSignals()

    def run(self):
        self.signals.started.emit(self.name)
        time.sleep(1.1)
        self.signals.completed.emit(self.name)


class startWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("4. Tasks in a QThreadPool")
        self.resize(540, 340)
        self.remaining = 0
        self.close_pending = False
        self.pool = QThreadPool(self)
        # 하나의 작업이 실행되는 동안 다음 작업은 큐에서 대기합니다.
        self.pool.setMaxThreadCount(1)

        self.queue_button = QPushButton("Queue tasks A and B")
        self.queue_button.clicked.connect(self.queue_tasks)
        self.status_label = QLabel("Ready (pool limit: 1)")
        self.log = QListWidget()
        layout = QVBoxLayout(self)
        layout.addWidget(self.queue_button)
        layout.addWidget(self.log)
        layout.addWidget(self.status_label)

    def queue_tasks(self):
        if self.remaining:
            return
        self.log.clear()
        self.remaining = 2
        self.queue_button.setEnabled(False)
        self.status_label.setText("Waiting for 2 tasks")

        for name in ("A", "B"):
            task = Task(name)
            signals = task.signals
            signals.started.connect(self.show_started)
            signals.completed.connect(self.show_completed)
            self.pool.start(task)

    @pyqtSlot(str)
    def show_started(self, name):
        self.log.addItem(f"{name} started")

    @pyqtSlot(str)
    def show_completed(self, name):
        self.log.addItem(f"{name} completed")
        self.remaining -= 1
        if self.remaining:
            self.status_label.setText(f"Waiting for {self.remaining} task(s)")
            return

        self.status_label.setText("Both tasks complete")
        self.queue_button.setEnabled(True)
        if self.close_pending:
            self.close()

    def closeEvent(self, event):
        if self.remaining:
            self.close_pending = True
            event.ignore()
            return
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = startWindow()
    window.show()
    sys.exit(app.exec())
