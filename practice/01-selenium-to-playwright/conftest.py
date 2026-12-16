import pytest

from pages.login_page import LoginPage


@pytest.fixture
def logged_in_page(page):
    """로그인까지 마친 페이지. 여러 테스트에서 반복되는 로그인 단계를 픽스처로 뺐다."""
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    return page
