import re

from playwright.sync_api import expect

from pages.login_page import LoginPage


def test_login_success(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile("inventory"))


def test_login_wrong_password(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "wrong_password")
    expect(login.error_message).to_contain_text("Epic sadface")


def test_login_empty_username(page):
    login = LoginPage(page)
    login.open()
    login.login("", "secret_sauce")
    expect(login.error_message).to_contain_text("Username is required")
