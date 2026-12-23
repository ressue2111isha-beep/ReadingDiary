from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QLineEdit, QPushButton, QLabel, QMessageBox)
from database import session, Record, GENRES


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)
        self.genre = QComboBox()
        self.genre.addItems(GENRES)
        self.month = QLineEdit()
        self.month.setPlaceholderText('Месяц (1-12)')
        self.pages = QLineEdit()
        self.pages.setPlaceholderText('Прочитано страниц')
        self.hours = QLineEdit()
        self.hours.setPlaceholderText('Потрачено часов')
        self.result = QLabel('Скорость чтения: —')

        for text, widget in [('Жанр:', self.genre), ('Месяц:', self.month),
                             ('Страницы:', self.pages), ('Часы:', self.hours)]:
            row = QHBoxLayout()
            row.addWidget(QLabel(text))
            row.addWidget(widget)
            lay.addLayout(row)

        calc_button = QPushButton('Рассчитать скорость')
        calc_button.clicked.connect(self.calc)
        save_button = QPushButton('Сохранить в БД')
        save_button.clicked.connect(self.save)
        for widget in (self.result, calc_button, save_button):
            lay.addWidget(widget)
        lay.addStretch()

    def _speed(self):
        try:
            pages = int(self.pages.text())
            hours = float(self.hours.text().replace(',', '.'))
        except ValueError:
            return None
        if pages <= 0 or not 0 < hours < float('inf'):
            return None
        return pages / hours

    def calc(self):
        speed = self._speed()
        if speed is None:
            QMessageBox.warning(self, 'Ошибка', 'Страницы и часы должны быть числами больше нуля')
        else:
            self.result.setText(f'Скорость чтения: {speed:.2f} стр/ч')

    def save(self):
        speed = self._speed()
        month = self.month.text()
        if speed is None or month not in [str(m) for m in range(1, 13)]:
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля корректно')
            return
        session.add(Record(genre=self.genre.currentText(), month=int(month),
                           pages=int(self.pages.text()),
                           hours=float(self.hours.text().replace(',', '.')),
                           speed=speed))
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')
        self.result.setText('Скорость чтения: —')
        for field in (self.month, self.pages, self.hours):
            field.clear()
