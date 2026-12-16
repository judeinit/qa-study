from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


def test_product_count(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    expect(inventory.item_names).to_have_count(6)


def test_add_to_cart(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_first_item_to_cart()
    expect(inventory.cart_badge).to_have_text("1")


def test_remove_from_cart(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_first_item_to_cart()
    inventory.go_to_cart()
    cart = CartPage(logged_in_page)
    cart.remove_first_item()
    # expect는 조건이 맞을 때까지 기다렸다가 확인한다 (기본 5초).
    expect(cart.items).to_have_count(0)
