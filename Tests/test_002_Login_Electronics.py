import time

#from selenium.webdriver.common.by import By

from selenium.webdriver.common.by import By

from pageObjects.CamerasHomePage import CamerasHomePageStart
from pageObjects.FlipkartHomePage import FlipkartHomePageStart
from utils.utility import click_element, find_element, get_text


class TestLoginFlipkart:
    base_url = "https://www.flipkart.com/"



    # def test_login_flipkart(self,setup):
    #     txt=get_text(setup,self.LOGIN)
    #     print(txt)


    # def test_LoginByEmailFlipkart(self, setup):
    #     # 'setup' is your driver instance from conftest.py
    #     assert "Online Shopping India" in setup.title

    def test_001_Electronics_to_addcart(self, setup, base_url):
        self.driver = setup
        self.driver.get(base_url)
        self.driver.maximize_window()

        self.home_page=FlipkartHomePageStart(self.driver)
        self.home_page.clickElectronics()
        self.home_page.clickCamera()
        self.home_page.clickDSLR()

        self.sony_home_page=CamerasHomePageStart(self.driver)
        self.sony_home_page.clickSonyCamera()
        # 2. Get all window handles
        windows = self.driver.window_handles

        # 3. Switch to the new window (usually the second one in the list)
        self.driver.switch_to.window(windows[1])
        time.sleep(5)
        self.sony_home_page.clickADDTOCART()







