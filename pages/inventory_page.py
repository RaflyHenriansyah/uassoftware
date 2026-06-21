from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # Locator disesuaikan dengan elemen navbar & katalog TokoKita
    NAV_PRODUK       = (By.ID, "nav-produk")
    NAV_KERANJANG    = (By.ID, "nav-keranjang")
    CART_BADGE       = (By.ID, "cart-count")
    LOGOUT_BTN       = (By.XPATH, "//button[text()='Keluar']")
    
    PRODUCT_CARDS    = (By.CLASS_NAME, "product-card")
    SEARCH_INPUT     = (By.ID, "search-input")
    
    # Elemen di dalam tab keranjang belanja
    BTN_REMOVE       = (By.CLASS_NAME, "btn-remove")
    BTN_TO_CHECKOUT  = (By.ID, "btn-to-checkout")
    SUM_TOTAL        = (By.ID, "sum-total")

    def get_product_count(self):
        return len(self.driver.find_elements(*self.PRODUCT_CARDS))

    def search_product(self, keyword):
        self.type(self.SEARCH_INPUT, keyword)

    def add_product_to_cart(self, product_id):
        # Dinamis sesuai dengan ID produk di HTML (1, 2, 3, dst.)
        btn_add = (By.ID, f"btn-add-{product_id}")
        self.click(btn_add)

    def get_cart_count(self):
        try:
            return int(self.get_text(self.CART_BADGE))
        except:
            return 0

    def go_to_cart(self):
        self.click(self.NAV_KERANJANG)

    def go_to_checkout(self):
        self.click(self.BTN_TO_CHECKOUT)
        
    def logout(self):
        self.click(self.LOGOUT_BTN)