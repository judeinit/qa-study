from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator(".cart_item")

    def remove_first_item(self):
        # Selenium 버전과 달리 "버튼이 준비될 때까지 / 사라질 때까지 기다리기" 코드가 없다.
        # Playwright는 클릭 전에 요소가 보이고 누를 수 있을 때까지 알아서 기다린다.
        self.items.first.get_by_role("button", name="Remove").click()
