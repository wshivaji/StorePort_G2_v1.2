from Base_Packages.Conftest import *


class store_port_g2:

    def __init__(self):
        pass

    def verify_store_port_g2_heading(self, page):
        try:
            sp_text = page.get_by_text("StorePort G2").first.inner_text()
            print(f"\nstore port g2 text: {sp_text}")

            return sp_text
        except Exception as ex:
            print(f"\nverify_store_port_g2_heading: {type(ex).__name__}")

    def verify_create_new_user(self, page):
        try:
            page.get_by_role("button", name="User Management").click()
            # page.get_by_label("Add User").get_by_role("button").click()
            page.locator("button[class='MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeSmall css-15nnysv']").click()
            page.locator("input[name=\"firstName\"]").click()
            page.locator("input[name=\"firstName\"]").fill(First_Name_User1)
            page.locator("input[name=\"firstName\"]").press("Tab")
            page.locator("input[name=\"lastName\"]").fill(Last_Name_User1)
            page.locator("input[name=\"lastName\"]").press("Tab")
            page.locator("input[name=\"email\"]").fill(Email_User1)
            page.get_by_role("button", name="Open").first.click()
            page.get_by_role("option", name="Gatekeeper").click()
            page.locator("input[name=\"jobTitle\"]").click()
            page.locator("input[name=\"jobTitle\"]").fill(Job_Title_User1)
            page.locator("input[name=\"department\"]").click()
            page.locator("input[name=\"department\"]").fill(Department_User1)
            page.locator("textarea[name=\"workAddress\"]").click()
            page.locator("textarea[name=\"workAddress\"]").fill(Work_address_User1)
            page.get_by_role("button", name="Open").nth(1).click()
            page.get_by_role("option", name="United States").click()
            page.get_by_role("button", name="Open").nth(2).click()
            page.get_by_role("option", name="Admin - Full", exact=True).click()
            page.get_by_role("checkbox", name="controlled").check()
            page.get_by_role("button", name="Save").click()
            # page.get_by_text("abc@gmail.com").click()
            email = page.get_by_text("abc@gmail.com")
            print(f"email: {email.inner_text()}")
            return email
        except Exception as ex:
            print(type(ex).__name__)

    def edit_existing_user_and_verify_user_edited_successfully(self, page):
        try:
            page.get_by_role("button", name="User Management").click()
            page.get_by_role("row", name="Gatekeeper abc abc abc@gmail.").get_by_role("button").first.click()
            page.locator("input[name=\"lastName\"]").click()
            page.locator("input[name=\"lastName\"]").fill("abc_edited")
            page.locator("input[name=\"lastName\"]").press("Tab")
            page.locator("input[name=\"jobTitle\"]").press("ArrowRight")
            page.locator("input[name=\"jobTitle\"]").fill("abc_edited")
            page.get_by_role("button", name="Save").click()
            edited = page.get_by_text("abc_edited").first
            print(f"edited text: {edited.inner_text()}")
            return edited
        except Exception as ex:
            print(type(ex).__name__)

    def click_on_edit_push_out_email_alerts_and_verify_Pushout_Email_Alerts_panel_displayed(self, page):
        try:
            page.get_by_role("button", name="User Management").click()
            page.get_by_test_id("ForwardToInboxIcon").first.click()
            # page.locator("button[class='MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium css-maoza2']").click()
            # page.get_by_label("Edit Pushout Email Alerts").get_by_role("button").click()
            heading = page.get_by_role("heading", name="Pushout Email Alerts")

            print(f"heading text: {heading.inner_text()}")

            return heading
        except Exception as ex:
            print(type(ex).__name__)

    def click_on_suspend_button_and_verify_popup_with_heading_displayed_as_Are_you_sure_you_want_to_suspend_this_user(self, page):
        try:
            page.get_by_role("button", name="User Management").click()
            page.get_by_test_id("PersonIcon").first.click()
            # page.get_by_label("Suspend").get_by_role("button").click() data-testid="PersonIcon"
            page.get_by_role("heading", name="Are you sure you want to").click()
            heading = page.get_by_role("heading", name="Are you sure you want to")

            return heading
        except Exception as ex:
            print(type(ex).__name__)

    def click_on_delete_button_and_verify_popup_with_heading_Are_you_sure_you_want_to_delete_this_user(self):
        pass
