from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.item_names = page.locator(".inventory_item_name")
        self.add_buttons = page.locator(".btn_inventory")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_first_item_to_cart(self):
        self.add_buttons.first.click()

    def go_to_cart(self):
        self.cart_link.click()
