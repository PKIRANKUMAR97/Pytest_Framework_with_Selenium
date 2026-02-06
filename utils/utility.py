# utils/utility.py
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def click_element(driver, locator, timeout=10):
    """Waits for an element to be clickable and then clicks it."""
    element = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )
    element.click()

def enter_text(driver, locator, text, timeout=10):
    """Waits for an element to be visible and sends keys."""
    element = WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )
    element.clear()
    element.send_keys(text)

def find_element(driver, locator, timeout=10):
    locator_find_element = WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )
    return locator_find_element

def get_text(driver, locator, timeout=10):
    text=find_element(driver, locator)
    return text.text

