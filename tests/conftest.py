import os
import sys
import pytest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5.QtWidgets import QApplication, QMessageBox


@pytest.fixture(scope='session', autouse=True)
def qapp():
    return QApplication.instance() or QApplication([])


@pytest.fixture(autouse=True)
def clean_db(monkeypatch):
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    import database, input_tab, chart_tab

    engine = create_engine('sqlite:///:memory:')
    database.Base.metadata.create_all(engine)
    sess = sessionmaker(bind=engine)()
    for module in (database, input_tab, chart_tab):
        monkeypatch.setattr(module, 'session', sess)
    yield sess
    sess.close()


@pytest.fixture(autouse=True)
def no_dialogs(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *args: None)
    monkeypatch.setattr(QMessageBox, 'warning', lambda *args: None)


@pytest.fixture
def filled_tab():
    from input_tab import InputTab
    tab = InputTab()
    tab.month.setText('3')
    tab.pages.setText('120')
    tab.hours.setText('4')
    return tab
