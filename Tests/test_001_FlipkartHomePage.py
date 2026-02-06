import time

from pageObjects.FlipkartHomePage import  FlipkartHomePageStart
from pageObjects.GroceryHomePage import GroceryHomePageStart
from pageObjects.MaazaMangoHome import MaazaProductPage


class Test_001_FlipkartHomePage:
    base_url = "https://www.flipkart.com/"


    def test_flipkart_home_page_to_maaza_add(self,setup,base_url):
        self.driver=setup
        self.driver.get(base_url)

        self.driver.maximize_window()

        self.home_page=FlipkartHomePageStart(self.driver)
        self.home_page.clickGrocery()

        self.grocery_home_page=GroceryHomePageStart(self.driver)
        self.grocery_home_page.searchGroceryProducts()

        self.grocery_home_page.clickMaaza()

        # SWITCH TO PRODUCT TAB
        self.driver.switch_to.window(self.driver.window_handles[-1])

        self.maaza_product_page = MaazaProductPage(self.driver)
        time.sleep(5)
        self.maaza_product_page.clickAdd()

        self.maaza_product_page.clickCart()
        time.sleep(5)
        #self.driver.close()