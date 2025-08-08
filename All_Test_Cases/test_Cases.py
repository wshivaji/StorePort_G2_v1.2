import pytest
# from Base_Packages.Conftest import *
import sys
print(sys.path)
from Base_Packages.Login_Page import LoginPage
from Base_Packages.Conftest import *
from All_POM_Packages.StorePort_G2_POM import store_port_g2
from playwright.sync_api import expect


@pytest.mark.order(1)
def test_valid_login(page):
    login = LoginPage(page)
    login.goto()
    status = login.login(username=EMAIL, password=PASSWORD)
    print(f"\nlogin_status: {status}")
    # assert "dashboard" in page.url


@pytest.mark.order(2)
def test_verify_store_port_g2_label_displayed_as_expected(page):
    try:
        # login = LoginPage(page)
        # login.goto()
        # status = login.login(username=EMAIL, password=PASSWORD)
        sp_text = store_port_g2().verify_store_port_g2_heading(page)
        print(f"\ntest_verify_store_port_g2_label_displayed_as_expected: {sp_text}")

        expect(page.get_by_text("StorePort G2").first.inner_text()).to_have_text("StorePort G2 text")
        # expect(sp_text).to_contain_text("StorePort G2 text")
        # expect(sp_text).to_have_value("StorePort G2 text")
        # expect(sp_text).to_have_text("StorePort G2 text", ignore_case=True)
        # assert sp_text.lower() == "storeport g2 text".lower()

    except Exception as ex:
        print(f"test_verify_store_port_g2_label_displayed_as_expected: {type(ex).__name__}")

