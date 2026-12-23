from matplotlib.backend_bases import MouseEvent
from chart_tab import ChartTab
from database import Record


def test_click_on_bar_shows_info(clean_db):
    clean_db.add(Record(genre='Роман', month=3, pages=120, hours=4, speed=30))
    clean_db.commit()
    tab = ChartTab()
    tab.draw()
    bar = tab._bars[0]
    x, y = bar.axes.transData.transform((bar.get_x() + bar.get_width() / 2,
                                         bar.get_height() / 2))
    tab.on_click(MouseEvent('button_press_event', tab.canvas, x, y, 1))
    assert '30.00' in tab.info.text()
