import os
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QPixmap
from PyQt5.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from lab_2.path_iterator import PathIterator


class MainWindow(QWidget):
    """Главное окно: выбор датасета и листание(?) изображений."""

    def __init__(self) -> None:
        """Создаёт окно и все элементы интерфейса."""
        super().__init__()
        self.setWindowTitle("Просмотр датасета")
        self.resize(700, 600)
        self.background = QPixmap(
            os.path.join(os.path.dirname(__file__), "background.jpg")
        )

        self.iterator = None
        self.history: list = []
        self.pos: int = -1
        self.current_pixmap = None

        self.image_label = QLabel("Выберите папку или файл аннотации")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setMinimumSize(1, 1)
        self.image_label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
        self.path_label = QLabel("")
        self.path_label.setAlignment(Qt.AlignCenter)

        folder_btn = QPushButton("Выбрать папку")
        file_btn = QPushButton("Выбрать файл аннотации")
        self.prev_btn = QPushButton("Назад")
        self.next_btn = QPushButton("Вперёд")
        self.prev_btn.setEnabled(False)
        self.next_btn.setEnabled(False)

        folder_btn.clicked.connect(self.choose_folder)
        file_btn.clicked.connect(self.choose_file)
        self.prev_btn.clicked.connect(self.show_prev)
        self.next_btn.clicked.connect(self.show_next)

        top = QHBoxLayout()
        top.addWidget(folder_btn)
        top.addWidget(file_btn)

        bottom = QHBoxLayout()
        bottom.addWidget(self.prev_btn)
        bottom.addWidget(self.next_btn)

        layout = QVBoxLayout(self)
        layout.addLayout(top)
        layout.addWidget(self.image_label, stretch=1)
        layout.addWidget(self.path_label)
        layout.addLayout(bottom)

    def choose_folder(self) -> None:
        """Выбор папки датасета."""
        folder = QFileDialog.getExistingDirectory(self, "Папка датасета")
        if folder:
            self.load_dataset(folder)

    def choose_file(self) -> None:
        """Выбор csv-файла аннотации."""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Файл аннотации", "", "CSV (*.csv)"
        )
        if file_path:
            self.load_dataset(file_path)

    def load_dataset(self, source: str) -> None:
        """Создаёт итератор из лабы 2 и показывает первое изображение.

        :param source: путь к папке или к csv-файлу аннотации
        """
        try:
            iterator = iter(PathIterator(source))
        except Exception as error:
            QMessageBox.warning(self, "Ошибка", str(error))
            return
        self.iterator = iterator
        self.history = []
        self.pos = -1
        self.current_pixmap = None
        self.show_next()

    def show_next(self) -> None:
        """Показывает следующее изображение.

        Если мы уже ходили назад, берёт путь из истории,
        иначе запрашивает новый путь у итератора.
        """
        if self.pos < len(self.history) - 1:
            self.pos += 1
        else:
            if self.iterator is None:
                return
            try:
                path = next(self.iterator)
            except StopIteration:
                self.iterator = None
                if not self.history:
                    self.current_pixmap = None
                    self.image_label.setPixmap(QPixmap())
                    self.image_label.setText("Файлы не найдены")
                    self.path_label.setText("")
                self.update_buttons()
                return
            self.history.append(path)
            self.pos = len(self.history) - 1
        self.show_current()

    def show_prev(self) -> None:
        """Возвращается к предыдущему изображению из истории."""
        if self.pos > 0:
            self.pos -= 1
            self.show_current()

    def show_current(self) -> None:
        """Показывает изображение с текущей позиции и подпись под ним."""
        path = self.history[self.pos]
        pixmap = QPixmap(path)
        if pixmap.isNull():
            self.current_pixmap = None
            self.image_label.setPixmap(QPixmap())
            self.image_label.setText("Не удалось открыть файл")
        else:
            self.current_pixmap = pixmap
            self.update_image()
        self.path_label.setText(f"{self.pos + 1}: {os.path.basename(path)}")
        self.update_buttons()

    def update_buttons(self) -> None:
        """Включает и выключает кнопки навигации."""
        self.prev_btn.setEnabled(self.pos > 0)
        self.next_btn.setEnabled(
            self.pos < len(self.history) - 1 or self.iterator is not None
        )

    def update_image(self) -> None:
        """Показывает изображение в исходном размере или уменьшенным.

        Пропорции сохраняются, увеличения нет.
        """
        if self.current_pixmap is None:
            return
        area = self.image_label.size()
        if (
            self.current_pixmap.width() > area.width()
            or self.current_pixmap.height() > area.height()
        ):
            shown = self.current_pixmap.scaled(
                area, Qt.KeepAspectRatio, Qt.SmoothTransformation
            )
        else:
            shown = self.current_pixmap
        self.image_label.setPixmap(shown)

    def resizeEvent(self, event) -> None:
        """Подгоняет изображение при изменении размера окна."""
        super().resizeEvent(event)
        self.update_image()

    def paintEvent(self, event) -> None:
        """Рисует фоновое изображение на всё окно."""
        if self.background.isNull():
            return
        painter = QPainter(self)
        scaled = self.background.scaled(
            self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation
        )
        x = (self.width() - scaled.width()) // 2
        y = (self.height() - scaled.height()) // 2
        painter.drawPixmap(x, y, scaled)
