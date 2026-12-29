"""시나리오 문장과 코드를 잇는 곳.

여기에 있는 스텝은 모든 feature 파일에서 쓸 수 있다.
"""
import re

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, then, when

from pages.shop import CheckoutPage, InventoryPage, LoginPage


def pytest_addoption(parser):
    # 버그를 심어 둔 계정(예: problem_user)으로 바꿔서 시나리오가 버그를 잡는지 확인할 때 쓴다.
    parser.addoption("--sauce-user", default="standard_user")


@pytest.fixture(autouse=True)
def short_timeout(page: Page):
    # 기본 30초를 다 기다리지 않게 한다.
    page.set_default_timeout(10_000)


# ---- 조건 ----

@given("로그인 화면을 열었다")
def open_login(page):
    LoginPage(page).open()


@given("로그인해서 상품 목록을 보고 있다")
def logged_in(page, request):
    login = LoginPage(page)
    login.open()
    login.login(request.config.getoption("--sauce-user"), "secret_sauce")
    expect(InventoryPage(page).items).to_have_count(6)


# 같은 동작이 조건으로도("담았다") 행동으로도("담으면") 쓰여서 함수 하나에 문장 두 개를 붙였다.
@given(parsers.parse('"{product}"을 장바구니에 담았다'))
@when(parsers.parse('"{product}"을 장바구니에 담으면'))
def add_to_cart(page, product):
    InventoryPage(page).add(product)


# ---- 행동 ----

# parse의 {이름}은 빈 값("")과 맞지 않아서, 빈 값도 받아야 하는 문장은 정규식으로 쓴다.
@when(parsers.re('아이디 "(?P<username>.*)", 비밀번호 "(?P<password>.*)"로 로그인하면'))
def login(page, username, password):
    LoginPage(page).login(username, password)


@when(parsers.parse('"{product}"을 장바구니에서 빼면'))
def remove_from_cart(page, product):
    InventoryPage(page).remove(product)


@when(parsers.re('이름 "(?P<first>.*)", 성 "(?P<last>.*)", 우편번호 "(?P<postal>.*)"로 배송 정보를 입력하면'))
def fill_info(page, first, last, postal):
    CheckoutPage(page).fill_info(first, last, postal)


@when("주문을 확정하면")
def finish_order(page):
    CheckoutPage(page).finish()


# ---- 결과 ----

@then("주문 확인 화면이 나온다")
def overview_is_open(page):
    expect(page).to_have_url(re.compile("checkout-step-two"))


@then("상품 목록이 보인다")
def list_is_visible(page):
    expect(InventoryPage(page).items).to_have_count(6)


@then(parsers.parse('"{message}" 안내가 나온다'))
def error_is_shown(page, message):
    expect(page.locator("[data-test='error']")).to_contain_text(message)


@then(parsers.parse("장바구니 개수가 {count}개로 표시된다"))
def cart_count(page, count):
    expect(InventoryPage(page).cart_badge).to_have_text(count)


@then("장바구니가 비어 있다")
def cart_is_empty(page):
    expect(InventoryPage(page).cart_badge).to_have_count(0)


@then(parsers.parse('"{text}" 문구가 보인다'))
def text_is_visible(page, text):
    expect(page.get_by_text(text)).to_be_visible()


def pytest_bdd_step_error(request, feature, scenario, step, exception):
    """실패했을 때 어느 문장에서 멈췄는지 결과에 보여 준다."""
    request.node.add_report_section(
        "call", "멈춘 문장", f"{feature.name} > {scenario.name}\n{step.keyword} {step.name}")
