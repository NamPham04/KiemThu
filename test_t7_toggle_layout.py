import pytest
pytestmark = pytest.mark.t7
def test_toggle_doi_bo_cuc(products_page):
    rong_truoc = products_page.wait_width_stable()
    print("so san pham:", products_page.item_count())
    rong_sau = products_page.toggle_and_wait(rong_truoc)
    print("truoc:", rong_truoc, "| sau:", rong_sau)
    assert rong_sau != rong_truoc
def test_toggle_hai_lan_tro_ve(products_page):
    rong_goc = products_page.wait_width_stable()
    rong_luoi = products_page.toggle_and_wait(rong_goc)
    assert rong_luoi != rong_goc
    rong_ve = products_page.toggle_and_wait(rong_luoi)
    print("goc:", rong_goc, "| luoi:", rong_luoi, "| ve:", rong_ve)
    assert rong_ve == rong_goc
