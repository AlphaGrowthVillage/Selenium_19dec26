
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class BillCalculator(BasePage):

    ITEM_PRICES = (
        By.CLASS_NAME,
        "inventory_item_price"
    )

    SUBTOTAL = (
        By.CLASS_NAME,
        "summary_subtotal_label"
    )

    TAX = (
        By.CLASS_NAME,
        "summary_tax_label"
    )

    TOTAL = (
        By.CLASS_NAME,
        "summary_total_label"
    )


    def convert_price(self, price_text):

        # Convert "$29.99" into 29.99

        return float(
            price_text.replace("$", "").strip()
        )


    def calculate_cart_subtotal(self):

        prices = self.driver.find_elements(
            *self.ITEM_PRICES
        )

        subtotal = 0

        print("\nCalculating product prices:")

        for item in prices:

            price = self.convert_price(
                item.text
            )

            print("Product price: $", price)

            subtotal += price

            self.pause()


        print(
            "\nCalculated Subtotal: $",
            round(subtotal, 2)
        )

        return round(subtotal, 2)


    def verify_checkout_bill(self):

        subtotal_text = self.wait_for_visible(
            self.SUBTOTAL
        ).text

        tax_text = self.driver.find_element(
            *self.TAX
        ).text

        total_text = self.driver.find_element(
            *self.TOTAL
        ).text


        subtotal = self.convert_price(
            subtotal_text.split(":")[-1]
        )

        tax = self.convert_price(
            tax_text.split(":")[-1]
        )

        total = self.convert_price(
            total_text.split(":")[-1]
        )


        print("\n========== FINAL BILL ==========")

        print("Subtotal: $", subtotal)

        print("Tax:      $", tax)

        print("Total:    $", total)

        print("================================")

        # Verify website calculation
        assert round(subtotal + tax, 2) == total, (
            "Bill calculation mismatch!"
        )

        print("PASS: Bill calculation verified")

        self.pause()

        return {
            "subtotal": subtotal,
            "tax": tax,
            "total": total
        }
