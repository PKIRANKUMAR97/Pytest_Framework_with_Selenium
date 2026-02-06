import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class CamerasHomePageStart:

    SONY_CAMERA="//div[normalize-space()='SONY ILCE-6700 Mirrorless Camera Body Only Made for Creators | 26.0 MP | Artificial Intelligence based...']"
    ADDTOCART = "//button[normalize-space()='Add to cart']"

    def __init__(self, driver):
        self.driver = driver

    def clickSonyCamera(self):
        self.driver.find_element(By.XPATH, self.SONY_CAMERA).click()

    def switch_to_new_window(self):
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[-1])

    def clickADDTOCART(self):
        wait = WebDriverWait(self.driver, 20)

        # while True:
        #     try:

        add_btn = wait.until(
                    EC.presence_of_element_located((By.XPATH, self.ADDTOCART))
                )

                # Scroll to button

        self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});",
                    add_btn
                )

                # Click when clickable

        wait.until(EC.element_to_be_clickable((By.XPATH, self.ADDTOCART))).click()

            #     break
            #
            # except:
            #     # Scroll down a bit and retry
            #     self.driver.execute_script("window.scrollBy(0, 500);")
            #     time.sleep(0.5)


