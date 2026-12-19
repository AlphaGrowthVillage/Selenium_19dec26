
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OrderCompletePage(BasePage):

    COMPLETE_HEADER = (
        By.CLASS_NAME,
        "complete-header"
    )


    def verify_order_complete(self):

        message = self.wait_for_visible(
            self.COMPLETE_HEADER
        ).text

        print("\n==============================")

        print("ORDER CONFIRMATION")

        print("==============================")

        print(message)

        assert (
            "Thank you for your order" in message
        ), "Order was not completed successfully!"

        print("\nPASS: Order completed successfully")

        self.take_screenshot(
            "05_order_complete.png"
        )

        self.pause()
