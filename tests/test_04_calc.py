def test_calc_shows_result(filled_tab):
    filled_tab.calc()
    assert '30.00' in filled_tab.result.text()
