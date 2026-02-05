import time
import json
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
from utils import config
import sys, os
print("Working dir:", os.getcwd())
print("Sys.path:", sys.path)

def test_login(driver):
    driver.get(config.APP_URL)
    time.sleep(5)

    login_page = LoginPage(driver)

    # Load users.json and take only the first item
    with open("utils/users.json") as f:
        users = json.load(f)

    first_user = users[0]   # <-- pick the first user

    login_page.enter_username(first_user["username"])
    login_page.enter_password(first_user["password"])
    login_page.click_login()
    time.sleep(5)

    # Optional: assertion
 #   assert "Dashboard" in driver.title

    driver.quit()
