import sys
from pathlib import Path
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QTextEdit, QVBoxLayout,
                             QSizePolicy)


class startWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.pixmap = QPixmap()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("10. Drop an text file")
        self.resize(600, 420)
        self.setAcceptDrops(True)
        self.label = QLabel("Drop ONE text file: TXT, MD.")
        self.label.setTextFormat(Qt.PlainText)
        self.label.setWordWrap(True)
        self.text = QTextEdit("Text preview")
        self.text.setReadOnly(True)
        self.text.setAcceptDrops(True)  # QTextEdit가 drop 이벤트를 가로채지 않도록 함
        self.text.setAlignment(Qt.AlignCenter)
        self.text.setMinimumSize(360, 240)
        # 원본 이미지 크기 때문에 창이 커지는 것을 방지
        self.text.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.text, 1)
        self.setLayout(layout)
        self.show()

    def text_path(self, mime_data):
        urls = mime_data.urls()
        if len(urls) != 1 or not urls[0].isLocalFile():
            return None
        path = Path(urls[0].toLocalFile())
        if path.is_file() and path.suffix.lower() in {".txt", ".md"}:
            return path
        return None

    def dragEnterEvent(self, event):
        if self.text_path(event.mimeData()) is not None:
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        path = self.text_path(event.mimeData())
        if path is None:
            event.ignore()
            return

        if path.suffix.lower() in {".txt", ".md"}:
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    text = f.read()
            except Exception as e:
                self.label.setText(f"Cannot read this text file: {e}. Previous preview kept.")
                event.ignore()
                return

        self.label.setText(f"Dropped: {path.name} ({path.suffix})")
        self.text.setPlainText(text)
        

        event.setDropAction(Qt.CopyAction)
        event.accept()


    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.show_text()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = startWindow()
    sys.exit(app.exec())
