from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MaazaProductPage:

    #Locators
    btn_ADD="//button[normalize-space() = 'Add']"
    clk_Cart_XPATH="//span[normalize-space()='Cart']"

    def __init__(self,driver):
        self.driver = driver

    def clickAdd(self):


        wait = WebDriverWait(self.driver, 10)

        add_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, self.btn_ADD))
        )

        # Scroll till the Add button
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", add_btn
        )

        wait.until(
            EC.element_to_be_clickable((By.XPATH, self.btn_ADD))
        ).click()

    def clickCart(self):
        wait = WebDriverWait(self.driver, 5)

        cart_clk=wait.until(
            EC.presence_of_element_located((By.XPATH, self.clk_Cart_XPATH)))

        cart_clk.click()


