import sys
from pathlib import Path
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtGui import QKeySequence
from PyQt5.QtWidgets import (
    QAction, QApplication, QFileDialog, QLabel, QMainWindow, QMessageBox,
    QPlainTextEdit, QStyle,
)


MAX_BYTES = 1024 * 1024
SAMPLE_DIR = Path(__file__).resolve().parent / "samples"


class startWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("7. Text Preview")
        self.resize(700, 400)
        self.preview = QPlainTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setPlaceholderText("Open the sample file to preview UTF-8 text.")
        self.setCentralWidget(self.preview)

        self.character_count = QLabel("0 chars")
        self.statusBar().addPermanentWidget(self.character_count)
        self.statusBar().showMessage("Ready")
        self.preview.textChanged.connect(self.update_character_count)

        self.create_actions()
        self.create_toolbar()
        self.create_menu()

    def create_actions(self):
        open_icon = self.style().standardIcon(QStyle.SP_DialogOpenButton)
        self.open_action = QAction(open_icon, "&Open…", self)
        self.open_action.setShortcut(QKeySequence.Open)
        self.open_action.setStatusTip("Choose a UTF-8 text file")
        self.open_action.triggered.connect(self.open_file)

        self.quit_action = QAction("&Quit", self)
        self.quit_action.setShortcut(QKeySequence.Quit)
        self.quit_action.triggered.connect(self.close)

        self.wrap_action = QAction("&Word wrap", self)
        self.wrap_action.setCheckable(True)
        self.wrap_action.toggled.connect(self.set_word_wrap)
        self.wrap_action.setChecked(True)

    def create_toolbar(self):
        self.toolbar = self.addToolBar("Preview tools")
        self.toolbar.setMovable(False)
        self.toolbar.setIconSize(QSize(20, 20))
        self.toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.toolbar.addAction(self.open_action)
        self.toolbar.addSeparator()
        self.toolbar.addAction(self.wrap_action)

    def create_menu(self):
        menu_bar = self.menuBar()
        menu_bar.setNativeMenuBar(False)
        file_menu = menu_bar.addMenu("&File")
        file_menu.addAction(self.open_action)
        file_menu.addSeparator()
        file_menu.addAction(self.quit_action)

        view_menu = menu_bar.addMenu("&View")
        view_menu.addAction(self.wrap_action)
        view_menu.addAction(self.toolbar.toggleViewAction())

    def open_file(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Open text file", str(SAMPLE_DIR),
            "Text files (*.txt *.md *.py);;All files (*)",
        )
        if not file_name:
            return

        path = Path(file_name)
        try:
            # 1 MiB 이하의 파일만 미리보기에 표시
            with path.open("rb") as file:
                data = file.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES:
                QMessageBox.warning(self, "File too large", "Choose a file up to 1 MiB.")
                return
            text = data.decode("utf-8-sig")
        except (OSError, UnicodeError) as error:
            QMessageBox.warning(self, "Open error", f"Choose a UTF-8 text file.\n{error}")
            return

        # 읽기에 성공하면 미리보기 내용과 상태를 갱신
        self.preview.setPlainText(text)
        self.statusBar().showMessage(f"Opened {path.name}", 3000)

    def update_character_count(self):
        count = len(self.preview.toPlainText())
        self.character_count.setText(f"{count} chars")

    def set_word_wrap(self, checked):
        mode = QPlainTextEdit.WidgetWidth if checked else QPlainTextEdit.NoWrap
        self.preview.setLineWrapMode(mode)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = startWindow()
    window.show()
    sys.exit(app.exec())
