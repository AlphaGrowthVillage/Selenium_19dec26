
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

from config import BASE_URL, USERNAME, PASSWORD


class LoginPage(BasePage):

    # Website element locations
    USERNAME_FIELD = (By.ID, "user-name")

    PASSWORD_FIELD = (By.ID, "password")

    LOGIN_BUTTON = (By.ID, "login-button")

    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")


    def open_website(self):

        self.driver.get(BASE_URL)

        print("Website opened successfully")

        self.pause()


    def login(self):

        # Enter username
        username = self.wait_for_visible(
            self.USERNAME_FIELD
        )

        username.send_keys(USERNAME)

        print("Username entered")

        self.pause()


        # Enter password
        password = self.driver.find_element(
            *self.PASSWORD_FIELD
        )

        password.send_keys(PASSWORD)

        print("Password entered")

        self.pause()


        # Click login button
        self.wait_for_clickable(
            self.LOGIN_BUTTON
        ).click()

        print("Login button clicked")

        self.pause()


        # Verify successful login
        self.wait_for_visible(
            self.INVENTORY_LIST
        )

        print("PASS: Login successful")

        self.take_screenshot(
            "01_login_success.png"
        )
