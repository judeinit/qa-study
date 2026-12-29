from playwright.sync_api import Page


class LoginPage:
    URL = "https://www.saucedemo.com"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)

    def login(self, username, password):
        self.page.locator("#user-name").fill(username)
        self.page.locator("#password").fill(password)
        self.page.locator("#login-button").click()


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator(".inventory_item")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def _button(self, product, label):
        return self.items.filter(has_text=product).get_by_role("button", name=label)

    def add(self, product):
        self._button(product, "Add to cart").click()

    def remove(self, product):
        self._button(product, "Remove").click()


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page

    def fill_info(self, first_name, last_name, postal_code):
        self.page.locator(".shopping_cart_link").click()
        self.page.locator("#checkout").click()
        self.page.locator("#first-name").fill(first_name)
        self.page.locator("#last-name").fill(last_name)
        self.page.locator("#postal-code").fill(postal_code)
        self.page.locator("#continue").click()

    def finish(self):
        self.page.locator("#finish").click()
