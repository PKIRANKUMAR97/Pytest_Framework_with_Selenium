from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys



class GroceryHomePageStart:
    # Locators
    text_searchGroceryProducts_XPATH="//form[@class='lilxh_ header-form-search']//input[@placeholder='Search grocery products in Supermart']"
    link_Maaza_XPATH="// div[normalize-space() = 'Maaza Mango Drink Original Flavor']"

    #
    def __init__(self,driver):
        self.driver = driver

    ##Action Methods

    def clickMaaza(self):
        self.driver.find_element(By.XPATH,self.link_Maaza_XPATH).click()

    def searchGroceryProducts(self):
        search_box=WebDriverWait(self.driver, 20).until(
        EC.element_to_be_clickable(
            (By.XPATH, self.text_searchGroceryProducts_XPATH)
        )
    )
        search_box.click()
        search_box.send_keys("Maaza")
        search_box.send_keys(Keys.ENTER)

        def switch_to_new_window(self):
            windows = self.driver.window_handles
            self.driver.switch_to.window(windows[-1])




