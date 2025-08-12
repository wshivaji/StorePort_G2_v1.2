import pytest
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


@pytest.mark.order(2)
def test_verify_store_port_g2_label_displayed_as_expected(page):
    sp_text = store_port_g2().verify_store_port_g2_heading(page)
    print(f"\ntest_verify_store_port_g2_label_displayed_as_expected: {sp_text}")
    expect(page.get_by_text("StorePort G2").first).to_be_visible()


@pytest.mark.order(3)
def test_create_new_user_and_verify_new_user_created_successfully(page):
    email = store_port_g2().verify_create_new_user(page)
    assert email.inner_text() == Email_User1


@pytest.mark.order(4)
def test_edit_existing_user_and_verify_user_edited_successfully(page):
    edited_text = store_port_g2().edit_existing_user_and_verify_user_edited_successfully(page)
    assert edited_text.inner_text() == "abc_edited"


@pytest.mark.order(5)
def test_click_on_edit_push_out_email_alerts_and_verify_Pushout_Email_Alerts_panel_displayed(page):
    heading = store_port_g2().click_on_edit_push_out_email_alerts_and_verify_Pushout_Email_Alerts_panel_displayed(page)
    print(f"heading text: {heading.inner_text()}")
    assert "Pushout Email Alerts" in heading.inner_text()

