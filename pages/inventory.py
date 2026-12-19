
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

from config import PRODUCT_IDS


class InventoryPage(BasePage):

    INVENTORY_LIST = (
        By.CLASS_NAME,
        "inventory_list"
    )

    CART_LINK = (
        By.CLASS_NAME,
        "shopping_cart_link"
    )


    def add_products(self):

        # Verify inventory page is visible
        self.wait_for_visible(
            self.INVENTORY_LIST
        )

        print("Inventory page opened")

        self.pause()


        # Add four products
        for product_id in PRODUCT_IDS:

            button = (
                By.ID,
                f"add-to-cart-{product_id}"
            )

            self.wait_for_clickable(
                button
            ).click()

            print(
                "Product added:",
                product_id
            )

            self.pause()


        print("All four products added")

        self.take_screenshot(
            "02_products_added.png"
        )


    def open_cart(self):

        self.wait_for_clickable(
            self.CART_LINK
        ).click()

        print("Shopping cart opened")

        self.pause()
