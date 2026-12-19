
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = (
        By.CLASS_NAME,
        "cart_item"
    )

    CHECKOUT_BUTTON = (
        By.ID,
        "checkout"
    )


    def get_product_names(self):

        items = self.driver.find_elements(
            *self.CART_ITEMS
        )

        names = []

        for item in items:

            name = item.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            ).text

            names.append(name)

        return names


    def show_cart(self):

        self.wait_for_visible(
            self.CHECKOUT_BUTTON
        )

        self.pause()

        products = self.get_product_names()

        print("\nProducts in Shopping Cart:")

        for product in products:

            print("-", product)

        print(
            "\nTotal products:",
            len(products)
        )

        self.take_screenshot(
            "03_cart_review.png"
        )

        return products


    def remove_product(self, product_name):

        items = self.driver.find_elements(
            *self.CART_ITEMS
        )

        for item in items:

            name = item.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            ).text

            if name == product_name:

                remove_button = item.find_element(
                    By.TAG_NAME,
                    "button"
                )

                remove_button.click()

                print(
                    "Removed product:",
                    product_name
                )

                self.pause()

                self.take_screenshot(
                    "04_product_removed.png"
                )

                return

        raise Exception(
            "Product not found: " + product_name
        )


    def proceed_to_checkout(self):

        self.wait_for_clickable(
            self.CHECKOUT_BUTTON
        ).click()

        print("Proceeding to checkout")

        self.pause()
