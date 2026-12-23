from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QPushButton, QLabel)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record, GENRES


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        self._bars, self._rows = [], []
        lay = QVBoxLayout(self)
        filters = QHBoxLayout()
        self.f_genre = QComboBox()
        self.f_genre.addItems(['Все'] + GENRES)
        self.f_month = QComboBox()
        self.f_month.addItems(['Все'] + [str(m) for m in range(1, 13)])
        button = QPushButton('Показать диаграмму')
        button.clicked.connect(self.draw)
        for widget in (QLabel('Жанр:'), self.f_genre,
                       QLabel('Месяц:'), self.f_month, button):
            filters.addWidget(widget)
        lay.addLayout(filters)
        self.info = QLabel('Нажмите на столбец')
        lay.addWidget(self.info)
        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)
        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def draw(self):
        query = session.query(Record)
        if self.f_genre.currentText() != 'Все':
            query = query.filter(Record.genre == self.f_genre.currentText())
        if self.f_month.currentText() != 'Все':
            query = query.filter(Record.month == int(self.f_month.currentText()))
        self._rows = query.order_by(Record.month, Record.genre).all()
        self._bars = []
        self.info.setText('Нажмите на столбец')
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        if not self._rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            positions = range(len(self._rows))
            self._bars = ax.bar(positions, [r.speed for r in self._rows])
            ax.set_xticks(positions)
            ax.set_xticklabels([f'{r.genre}\nмес. {r.month}' for r in self._rows],
                               rotation=45, ha='right', fontsize=8)
            ax.set_ylabel('Страниц в час')
            ax.set_title('Скорость чтения')
            self.figure.tight_layout()
        self.canvas.draw()

    def on_click(self, event):
        for bar, row in zip(self._bars, self._rows):
            if bar.contains(event)[0]:
                self.info.setText(f'{row.genre}, месяц {row.month}: {row.speed:.2f} стр/ч')
                break

    def on_move(self, event):
        over = any(bar.contains(event)[0] for bar in self._bars)
        self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)
