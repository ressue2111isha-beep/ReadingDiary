from database import Record


def test_save_adds_record(filled_tab, clean_db):
    filled_tab.save()
    record = clean_db.query(Record).one()
    assert (record.month, record.pages, record.speed) == (3, 120, 30)
