import sys
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtWidgets import (
    QAction, QApplication, QMainWindow, QPlainTextEdit, QStyle, QToolBar,
)


class startWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("6. QToolBar and shared actions")
        self.resize(640, 360)
        self.preview = QPlainTextEdit()
        self.preview.setReadOnly(True)
        self.setCentralWidget(self.preview)
        self.statusBar().showMessage("Ready")
        self.create_actions()
        self.create_toolbar()
        self.create_menu()

    def create_actions(self):
        # Qt 기본 아이콘을 사용하므로 별도 이미지 파일이 필요 없음
        icon = self.style().standardIcon(QStyle.SP_FileIcon)
        self.sample_action = QAction(icon, "Show &sample", self)
        self.sample_action.setShortcut("Ctrl+L")
        self.sample_action.setStatusTip("Load the sample text into the preview")
        self.sample_action.triggered.connect(self.show_sample)

        icon = self.style().standardIcon(QStyle.SP_DialogResetButton)
        self.clear_action = QAction(icon, "&Clear preview", self)
        self.clear_action.setEnabled(False)
        self.clear_action.triggered.connect(self.preview.clear)
        self.preview.textChanged.connect(self.update_clear_action)

    def create_toolbar(self):
        self.toolbar = QToolBar("Preview tools", self)
        self.toolbar.setIconSize(QSize(20, 20))
        self.toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.toolbar.setAllowedAreas(Qt.TopToolBarArea | Qt.BottomToolBarArea | Qt.LeftToolBarArea | Qt.RightToolBarArea)
        self.toolbar.setFloatable(True)
        self.toolbar.addAction(self.sample_action)
        self.toolbar.addSeparator()
        self.toolbar.addAction(self.clear_action)
        self.addToolBar(self.toolbar)

    def create_menu(self):
        menu_bar = self.menuBar()
        menu_bar.setNativeMenuBar(False)
        file_menu = menu_bar.addMenu("&File")
        file_menu.addAction(self.sample_action)
        file_menu.addAction(self.clear_action)
        view_menu = menu_bar.addMenu("&View")
        view_menu.addAction(self.toolbar.toggleViewAction())

    def show_sample(self):
        self.preview.setPlainText("One QAction, one slot, three ways to run it.")
        self.statusBar().showMessage("Sample loaded", 2500)

    def update_clear_action(self):
        self.clear_action.setEnabled(not self.preview.document().isEmpty())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = startWindow()
    window.show()
    sys.exit(app.exec())
