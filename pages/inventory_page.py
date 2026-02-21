from playwright.sync_api import expect
from pages.login_page import LoginPage
import allure


class InventoryPage(LoginPage):
    
    def __init__(self, page):
        super().__init__(page)
        self.add_card_buttnon = self.page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_counter = self.page.locator("xpath=//*[@data-test='shopping-cart-badge']")
        self.remove_btn = self.page.get_by_role("button", name="Remove")
        
    
    @allure.step("Открываем каталог товаров")  
    def open_inventory(self, username:str, password:str):
        self.open()
        self.login(username, password)    
        
    @allure.step("Добавляем товар к корзину")  
    def add_cart(self):
        self.add_card_buttnon.click()
        
    @allure.step("Удаляем товар с корзины")  
    def remove_cart(self):
        self.remove_btn.click()