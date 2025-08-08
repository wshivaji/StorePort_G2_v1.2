from Base_Packages.Conftest import *


class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = '//input[@name="username"]'
        self.password_input = '//input[@name="password"]'
        self.login_button = '//input[@value="Sign In"]'

    def goto(self):
        self.page.goto(store_port_login_url)

    def login(self, username, password):
        try:
            self.page.wait_for_timeout(DELAY*2)
            # self.page.wait_for_timeout(DELAY)
            # self.page.wait_for_timeout(DELAY)
            self.page.fill(self.username_input, username)
            self.page.wait_for_timeout(DELAY)
            self.page.click('//input[@value="Next"]')
            self.page.wait_for_timeout(DELAY)
            self.page.fill('//input[@name="password"]', password)
            self.page.wait_for_timeout(DELAY)
            self.page.click('//input[@value="Sign In"]')
            self.page.wait_for_timeout(DELAY)
            self.page.get_by_role("button", name="Send me the code").click()
            self.page.wait_for_timeout(DELAY)
            self.page.get_by_text("Enable access without MFA for").click()
            self.page.wait_for_timeout(DELAY)
            self.page.get_by_role("textbox", name="Verification code").click()
            self.page.wait_for_timeout(DELAY*14)
            self.page.get_by_role("button", name="Sign In").click()
            self.page.get_by_text("StorePort G2").first.click()
            sp_text = self.page.get_by_text("StorePort G2").first.inner_text()
            print(f"store port g2 text: {sp_text}")
            return "StorePort G2" == sp_text
        except Exception as ex:
            print(f"login : {type(ex).__name__}")


