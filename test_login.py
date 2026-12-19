
from driver_factory import create_driver, create_wait

from pages.login import LoginPage


driver = create_driver()

wait = create_wait(driver)

try:

    login = LoginPage(driver, wait)

    login.open_website()

    login.login()

    print("LOGIN TEST PASSED!")

    input("Press Enter to close browser...")

finally:

    driver.quit()
