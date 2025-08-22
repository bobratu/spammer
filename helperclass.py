import time

from selenium.webdriver.common.by import By


class DriverHelper:

    def __init__(self, driver):
        self.driver = driver;

    @staticmethod
    def wait_for_element(driver, by, selector, timeout = 0.1, max_retries = 100):
        retries = 0

        while True:
            retries += 1
            if (retries >= max_retries & max_retries != -1): return
            try:
                return driver.find_element(by, selector)
            except:
                driver.implicitly_wait(timeout)
                continue