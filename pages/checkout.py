
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

from config import (
    FIRST_NAME,
    LAST_NAME,
    POSTAL_CODE
)


class CheckoutPage(BasePage):

    FIRST_NAME_FIELD = (
        By.ID,
        "first-name"
    )

    LAST_NAME_FIELD = (
        By.ID,
        "last-name"
    )

    POSTAL_CODE_FIELD = (
        By.ID,
        "postal-code"
    )

    CONTINUE_BUTTON = (
        By.ID,
        "continue"
    )

    FINISH_BUTTON = (
        By.ID,
        "finish"
    )


    def enter_customer_details(self):

        # Enter first name
        self.wait_for_visible(
            self.FIRST_NAME_FIELD
        ).send_keys(FIRST_NAME)

        print("First name entered")

        self.pause()


        # Enter last name
        self.driver.find_element(
            *self.LAST_NAME_FIELD
        ).send_keys(LAST_NAME)

        print("Last name entered")

        self.pause()


        # Enter postal code
        self.driver.find_element(
            *self.POSTAL_CODE_FIELD
        ).send_keys(POSTAL_CODE)

        print("Postal code entered")

        self.pause()


        # Continue to order overview
        self.wait_for_clickable(
            self.CONTINUE_BUTTON
        ).click()

        print("Checkout overview opened")

        self.pause()


    def finish_order(self):

        self.wait_for_clickable(
            self.FINISH_BUTTON
        ).click()

        print("Finish button clicked")

        self.pause()
