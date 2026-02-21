from playwright.sync_api import expect
import allure


def test_happy_open_page(inventory_page):
    allure.dynamic.title("Открываем страницу каталога товаров")
    inventory_page.open_inventory("standard_user", "secret_sauce")
    expect(inventory_page.page).to_have_url("https://www.saucedemo.com/inventory.html")
    

def test_happy_add_to_cart(inventory_page):
    allure.dynamic.title("Добавляем товар в корзину")
    inventory_page.open_inventory("standard_user", "secret_sauce")
    inventory_page.add_cart()  
    
    expect(inventory_page.cart_counter).to_have_text("1")


def test_happy_remove(inventory_page):
    allure.dynamic.title("Удалем товар из корзины")
    inventory_page.open_inventory("standard_user", "secret_sauce")
    inventory_page.add_cart()
    inventory_page.remove_cart()
    
    expect(inventory_page.cart_counter).not_to_be_visible()