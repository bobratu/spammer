from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from helperclass import DriverHelper

votes = 0

driver = webdriver.Firefox()
popup_closed = False
while True:
    driver.get('https://www.oklahoman.com/story/sports/high-school/football/2025/08/19/vote-who-is-best-oklahoma-high-school-defensive-lineman-for-2025/85703398007/')

    if not popup_closed:
        popup = DriverHelper.wait_for_element(driver, By.CSS_SELECTOR, ".gnt_mol_xb", 0.5, 50)
        popup.click()
        popup_closed = True

    ActionChains(driver)\
        .scroll_by_amount(0,100000)\
        .perform()

    ActionChains(driver)\
        .scroll_by_amount(0,100000)\
        .perform()

    element = DriverHelper.wait_for_element(driver,By.CLASS_NAME, "gnt_em_pd_if")
    driver.switch_to.frame(element)

    tripp_button = DriverHelper.wait_for_element(driver,By.ID,"PDI_answer70042441")
    tripp_button.click()

    submit_button = DriverHelper.wait_for_element(driver,By.ID, "pd-vote-button15908244")
    submit_button.click()
    votes += 1
    print(votes)