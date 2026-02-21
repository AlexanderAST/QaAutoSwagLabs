from playwright.sync_api import expect
import allure

def test_happy_login(login_page) -> None:
    allure.dynamic.title("Успешный логин")
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    
    expect(login_page.page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_locked_user(login_page) -> None:
    allure.dynamic.title("Пользователь заблочен≠")
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    
    
    login_page.show_error_message()
    

