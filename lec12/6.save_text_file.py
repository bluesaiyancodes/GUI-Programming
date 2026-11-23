import sys
from pathlib import Path
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QImage, QColor, QPixmap
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel,
                             QPlainTextEdit, QHBoxLayout, QVBoxLayout,
                             QFileDialog, QMessageBox)


class startWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.selected_filter = "Text files (*.txt)"
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("6. Save text or RGB pixels")
        self.resize(700, 620)
        self.editor = QPlainTextEdit()
        self.editor.setPlainText("My first saved text file.\n나의 첫 번째 텍스트 파일!")

        sample_button = QPushButton("Load RGB sample")
        sample_button.clicked.connect(self.load_rgb_sample)
        preview_button = QPushButton("Preview RGB pixels")
        preview_button.clicked.connect(self.preview_pixels)
        buttons = QHBoxLayout()
        buttons.addWidget(sample_button)
        buttons.addWidget(preview_button)

        hint = QLabel("PNG input: R,G,B per pixel (0-255).\n"
                      "Separate pixels with spaces and image rows with newlines.\n"
                      "Example row: 255,0,0 0,255,0 0,0,255")
        self.preview = QLabel("RGB image preview")
        self.preview.setAlignment(Qt.AlignCenter)
        self.preview.setFixedHeight(180)

        button = QPushButton("Save As...")
        button.clicked.connect(self.save_file)
        self.label = QLabel("Save ordinary text as .txt, or load RGB values to save a .png.")
        self.label.setTextFormat(Qt.PlainText)
        self.label.setWordWrap(True)

        layout = QVBoxLayout()
        layout.addWidget(self.editor)
        layout.addLayout(buttons)
        layout.addWidget(hint)
        layout.addWidget(self.preview)
        layout.addWidget(button)
        layout.addWidget(self.label)
        self.setLayout(layout)
        self.show()

    def load_rgb_sample(self):
        # 한 줄 = 이미지의 한 행 / RGB 세 값 = 한 픽셀의 색상
        self.editor.setPlainText(
            "255,0,0 0,255,0 0,0,255\n"
            "255,255,0 0,255,255 255,0,255\n"
            "255,255,255 128,128,128 0,0,0")
        self.preview_pixels()

    def image_from_text(self):
        # 예: 빨강 (255,0,0), 초록 (0,255,0), 파랑 (0,0,255)
        rows = [line.split() for line in self.editor.toPlainText().strip().splitlines()]
        if not rows or not rows[0]:
            raise ValueError("Enter RGB pixels, or click 'Load RGB sample'.")
        width, height = len(rows[0]), len(rows)
        if width > 128 or height > 128:
            raise ValueError("This demo supports images up to 128 x 128 pixels.")
        if any(len(row) != width for row in rows):
            raise ValueError("Every row must have the same number of pixels.")

        image = QImage(width, height, QImage.Format_RGB32)
        for y, row in enumerate(rows):
            for x, pixel in enumerate(row):
                try:
                    rgb = [int(value) for value in pixel.split(",")]
                except ValueError:
                    raise ValueError(f"Row {y + 1}, pixel {x + 1}: use integers R,G,B.")
                if len(rgb) != 3 or any(value < 0 or value > 255 for value in rgb):
                    raise ValueError(f"Row {y + 1}, pixel {x + 1}: use three values from 0 to 255.")
                # x = 열, y = 행. 좌표는 (0, 0)부터 시작
                image.setPixelColor(x, y, QColor(*rgb))
        return image

    def show_pixels(self, image):
        # 화면에서만 확대. 실제 저장 이미지는 입력한 픽셀 수 그대로 유지
        # FastTransformation: 확대할 때 색을 섞지 않아 픽셀 경계가 선명함
        self.preview.setPixmap(QPixmap.fromImage(image).scaled(
            320, 180, Qt.KeepAspectRatio, Qt.FastTransformation))

    def preview_pixels(self):
        try:
            image = self.image_from_text()
        except ValueError as error:
            QMessageBox.warning(self, "RGB input error", str(error))
            return
        self.show_pixels(image)
        self.selected_filter = "PNG images (*.png)"
        self.label.setText(f"{image.width()} x {image.height()} pixels. Preview enlarged.")

    def save_file(self):
        # 필터는 선택할 파일 형식만 지정. PNG 데이터는 QImage.save()로 생성
        # 기본 설정에서는 기존 파일을 선택하면 덮어쓰기 확인을 표시
        default_name = "pixels.png" if self.selected_filter.startswith("PNG") else "note.txt"
        file_name, selected_filter = QFileDialog.getSaveFileName(
            self, "Save text or image", str(Path.home() / default_name),
            "Text files (*.txt);;PNG images (*.png);;All files (*)", self.selected_filter)
        if not file_name:
            return

        # .png를 입력하거나 PNG 필터를 고르면 RGB 데이터를 이미지로 저장
        is_png = Path(file_name).suffix.lower() == ".png" or selected_filter.startswith("PNG")
        if is_png:
            if Path(file_name).suffix.lower() != ".png":
                QMessageBox.warning(self, "PNG filename", "Use a .png filename, such as pixels.png.")
                return
            try:
                image = self.image_from_text()
            except ValueError as error:
                QMessageBox.warning(self, "RGB input error", str(error))
                return
            # save()는 PNG 형식으로 인코딩하며, 성공 여부를 bool로 반환
            if not image.save(file_name, "PNG"):
                QMessageBox.warning(self, "Save error", "Could not save the PNG image.")
                return
            self.show_pixels(image)
            self.selected_filter = "PNG images (*.png)"
            self.label.setText(f"Saved PNG: {file_name}\n{image.width()} x {image.height()} pixels")
            return

        try:
            with open(file_name, "w", encoding="utf-8") as file:
                file.write(self.editor.toPlainText())
        except (OSError, UnicodeError) as error:
            QMessageBox.warning(self, "Save error", str(error))
            return

        self.selected_filter = selected_filter or "Text files (*.txt)"
        self.label.setText(f"Saved: {file_name}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = startWindow()
    sys.exit(app.exec())
