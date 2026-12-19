
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from config import WAIT_TIMEOUT

def create_driver():

    # Configure Chrome
    options = webdriver.ChromeOptions()

    # Open Chrome in maximized mode
    options.add_argument("--start-maximized")

    # Launch browser
    driver = webdriver.Chrome(options=options)

    return driver

def create_wait(driver):

    # Create explicit wait
    wait = WebDriverWait(driver, WAIT_TIMEOUT)

    return wait