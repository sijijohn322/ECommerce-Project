from pages.loginpage import LoginPage
from utils.testdata import generate_user
from playwright.sync_api import expect
from pages.homepage import HomePage
from tests.ui.registeruserpageTest import register_new_user


def verify_signup(page):

    user = generate_user()

    login = LoginPage(page)
    login.navigate()
    login.login(
                EMAIL,
                PASSWORD
            )        
    
    assert page.locator(
            "text=Logged in as"
        ).is_visible()

    expect(
    page.get_by_text("Enter Account Information")
).to_be_visible()

def test_login_valid_user(page):

    login_page = LoginPage(page)
    home_page = HomePage(page)
    register_user=register_new_user(page)

    #logout the new user
    home_page.logout()

    # Navigate
    login_page.navigate()

    # Verify Login Page
    login_page.verify_login_page()
    tempEmail=login_page.loginAccounts.pop()
    # Login
    login_page.login(tempEmail,"testuser49q@gmail.com")

    # Verify Login Success
    home_page.verify_logged_in_user()

    # Delete Account
    home_page.click_delete_account()

    # Verify Account Deleted
    home_page.verify_account_deleted()

    from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config import BASE_URL, EMAIL, PASSWORD


def test_login(page):
    page.goto(
        BASE_URL,
        wait_until="domcontentloaded",
        timeout=60000
    )

    home = HomePage(page)
    home.open_signup_login()

    