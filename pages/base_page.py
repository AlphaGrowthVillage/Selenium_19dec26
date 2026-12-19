
import time

from selenium.webdriver.support import expected_conditions as EC

from config import ACTION_DELAY

class BasePage:

    def __init__(self, driver, wait):

        self.driver = driver
        self.wait = wait

    # Pause between browser actions
    def pause(self):

        time.sleep(ACTION_DELAY)

    # Wait for an element to become visible
    def wait_for_visible(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    # Wait for an element to become clickable
    def wait_for_clickable(self, locator):

        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    # Take screenshot
    def take_screenshot(self, filename):

        import os

        os.makedirs("screenshots", exist_ok=True)

        self.driver.save_screenshot(
            os.path.join("screenshots", filename)
        )

        print("Screenshot saved:", filename)