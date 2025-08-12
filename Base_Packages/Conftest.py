import pytest
from Base_Packages.Singleton_Browser import SingletonBrowser
import logging


# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Define global variables
store_port_login_url = "https://g2-cr-client-web-489921633482.us-central1.run.app/login"
FIRST_NAME = "core"
LAST_NAME = "user"
PASSWORD = "Right_1r1s"
EMAIL = "shivaji.wankhede@facefirst.com"
JOB_TITLE = "QA"
DEPARTMENT = "QA DEPT"
WORK_ADDRESS = "TEST WORK ADDRESS"
COUNTRY = ['Canada', 'Australia', 'United States']
ROLE = ['Admin - Full', 'Admin - Full (Engineering)', 'Customer Experience', 'Full Access (Engineering, except Admin)', 'Full Access except Admin', 'Sales', 'Sales + Tech Tools', 'Tech Services', 'Tech Services UK', 'Tech Services with User Admin', 'Theft Investigator', 'Tradeshow Demo User']
STORE_PERMISSIONS = ['Gatekeeper', '4 Way Market']
DELAY = 2000

# ------ Create New User Data --------
First_Name_User1 = "abc"
Last_Name_User1 = "abc"
Email_User1 = "abc@gmail.com"
Company_User1 = "abc"
Job_Title_User1 = "abc"
Department_User1 = "abc"
Work_address_User1 = "abc"
Country_User1 = "abc"
Role_User1 = "abc"



@pytest.fixture(scope="session", autouse=True)
def browser():
    browser = SingletonBrowser()
    yield browser
    # browser.close()


@pytest.fixture(scope="function")
def page(browser):
    yield browser.get_page()


def open_login_page(page, url: str):
    try:
        page.goto(url)
        page.wait_for_timeout(8000)
    except Exception as ex:
        print(type(ex).__name__)


def fill_username(page, username: str):
    try:
        page.fill('//input[@name="username"]', username)
        page.wait_for_timeout(DELAY)
    except Exception as ex:
        print(f"\nfill_username: {type(ex).__name__}")


def click_next(page):
    try:
        page.locator('//input[@value="Next"]').click()

        page.wait_for_timeout(DELAY)
    except Exception as ex:
        print(f"\nclick_next: {type(ex).__name__}")


def fill_password(page, password: str):
    try:
        page.fill('//input[@name="password"]', password)
        page.wait_for_timeout(DELAY)
    except Exception as ex:
        print(f"\nfill_password: {type(ex).__name__}")


def click_sign_in(page):
    try:
        page.click('//input[@value="Sign In"]')
        page.wait_for_timeout(DELAY)
    except Exception as ex:
        print(f"\nclick_sign_in: {type(ex).__name__}")


def click_send_code(page):
    try:
        page.click('//input[@value="Send me the code"]')
        page.wait_for_timeout(DELAY)
    except Exception as ex:
        print(f"\nclick_send_code: {type(ex).__name__}")


def wait_for_code_verification(page):
    try:
        page.wait_for_timeout(70000)
    except Exception as ex:
        print(f"\nwait_for_code_verification: {type(ex).__name__}")


def click_on_checkbox_enable_access_without_MFA_for_24_hours(page):
    try:
        page.get_by_text("Enable access without MFA for").click()
        page.wait_for_timeout(DELAY)
    except Exception as ex:
        print(f"\nclick_on_checkbox_enable_access_without_MFA_for_24_hours: {type(ex).__name__}")


def click_on_sign_in_button(page):
    try:
        page.get_by_role("button", name="Sign In").click()
        page.wait_for_timeout(5000)
    except Exception as ex:
        print(f"\nclick_on_sign_in_button: {type(ex).__name__}")


def get_store_port_g2_heading(page):
    try:
        text = page.get_by_text("StorePort G2").inner_text()
        page.wait_for_timeout(DELAY)
        return text
    except Exception as ex:
        print(f"\nget_store_port_g2_heading: {type(ex).__name__}")

