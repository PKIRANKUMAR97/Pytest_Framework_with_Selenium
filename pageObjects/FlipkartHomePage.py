from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FlipkartHomePageStart:
    ## Locators
    lnk_HomePage_XPATH="//img[@alt='Grocery']"
    # LOGIN = (By.XPATH, "//span[text()='Login']")
    ELECTRONICS =  "//span[text()='Electronics']"
    CAMERAS = "//a[text()='Cameras & Accessories']"
    DSLR = "//a[text()='DSLR & Mirrorless']"



    ## Constructors
    def __init__(self, driver):
        self.driver = driver

    ## Action Methods
    def clickGrocery(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable((By.XPATH,self.lnk_HomePage_XPATH))).click()

    def clickElectronics(self):
        self.driver.find_element(By.XPATH, self.ELECTRONICS).click()

    def clickCamera(self):
        self.driver.find_element(By.XPATH, self.CAMERAS).click()

    def clickDSLR(self):
        self.driver.find_element(By.XPATH, self.DSLR).click()

    # def switch_to_new_window(self):
    #     windows = self.driver.window_handles
    #     self.driver.switch_to.window(windows[-1])







