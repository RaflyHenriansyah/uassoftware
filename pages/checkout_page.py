from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    # Locator disesuaikan dengan Form Pengiriman di TokoKita
    FIRST_NAME     = (By.ID, "co-nama")
    PHONE_NUM      = (By.ID, "co-telp")
    ADDRESS        = (By.ID, "co-alamat")
    CITY           = (By.ID, "co-kota")
    PROVINCE_SEL   = (By.ID, "co-provinsi")
    
    FINISH_BTN     = (By.ID, "btn-place-order")
    CO_TOTAL_PRICE = (By.ID, "co-total")
    SUCCESS_MSG    = (By.CLASS_NAME, "success-icon")
    ORDER_ID       = (By.ID, "order-id-display")

    def fill_info(self, first_name, phone, address, city, province=None):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.PHONE_NUM, phone)
        self.type(self.ADDRESS, address)
        self.type(self.CITY, city)
        if province:
            self.click((By.XPATH, f"//select[@id='co-provinsi']/option[text()='{province}']"))

    def finish_checkout(self):
        self.click(self.FINISH_BTN)

    def is_order_confirmed(self):
        # Mengembalikan nilai True jika ikon sukses centang hijau tampil
        return self.driver.find_element(*self.SUCCESS_MSG).is_displayed()