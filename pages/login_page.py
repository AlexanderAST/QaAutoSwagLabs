from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import allure

class LoginPage(BasePage):    
    
    def __init__(self, page):
        super().__init__(page)
        self.username = self.page.locator('[data-test="username"]')
        self.password = self.page.get_by_placeholder("Password")
        self.login_button = self.page.get_by_role("button", name="Login")
    
    def open(self):
        self.page.goto("https://www.saucedemo.com")
    
    
    @allure.step("Логиним пользователя")    
    def login(self, login, pswd):
        
        self.username.fill(login)
        self.password.fill(pswd)
        
        self.login_button.click()
        
    
    @allure.step("Видим ошибку")        
    def show_error_message(self):
        error_message = self.page.locator('[data-test="error"]')
        
        expect(error_message).to_be_visible()