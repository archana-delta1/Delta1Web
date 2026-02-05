from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username = (By.XPATH, "/html/body/div[1]/div/div/div/div[2]/div[1]/div[1]/div/input")   # adjust based on actual HTML
        self.password = (By.XPATH, "/html/body/div[1]/div/div/div/div[2]/div[1]/div[2]/div/input")
        self.login_button = (By.XPATH, "/html/body/div[1]/div/div/div/div[2]/div[1]/button")

    def enter_username(self, value):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.username)
        ).send_keys(value)

    def enter_password(self, value):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.password)
        ).send_keys(value)

    def click_login(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()
