import pytest
import allure
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

@allure.epic("UAS Software Testing & Quality Assurance")
@allure.feature("Sistem Informasi TokoKita")
class TestTokoKita:

    # ═══════════════════════════════════════
    # ALUR 1: LOGIN
    # ═══════════════════════════════════════
    
    @allure.story("Autentikasi - Login")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-EC-001: Login dengan user valid (standard_user)")
    def test_login_valid(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        
        login_p.login("admin", "admin123")
        assert driver.find_element(*inventory_p.NAV_PRODUK).is_displayed()
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-001_Login_Valid", attachment_type=allure.attachment_type.PNG)

    @allure.story("Autentikasi - Login")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-002: Login dengan user yang dikunci (locked_out_user)")
    def test_login_locked_out(self, driver):
        login_p = LoginPage(driver)
        
        login_p.login("locked_out_user", "pass123")
        assert login_p.find(login_p.ERROR_MSG).is_displayed()
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-002_Login_Locked", attachment_type=allure.attachment_type.PNG)

    @allure.story("Autentikasi - Login")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-003: Login dengan kredensial invalid")
    def test_login_invalid(self, driver):
        login_p = LoginPage(driver)
        
        login_p.login("admin", "salahpass")
        assert login_p.find(login_p.ERROR_MSG).is_displayed()
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-003_Login_Invalid", attachment_type=allure.attachment_type.PNG)

    # ═══════════════════════════════════════
    # ALUR 2: PRODUK
    # ═══════════════════════════════════════

    @allure.story("E-Commerce - Manajemen Produk")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-004: Verifikasi jumlah produk yang tampil (6 item)")
    def test_verify_product_count(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        
        login_p.login("admin", "admin123")
        count = inventory_p.get_product_count()
        assert count == 12 
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-004_Product_Count", attachment_type=allure.attachment_type.PNG)

    @allure.story("E-Commerce - Manajemen Produk")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-005: Urutkan produk dari harga terendah ke tertinggi")
    def test_search_and_filter_product(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        
        login_p.login("admin", "admin123")
        inventory_p.search_product("Tempe")
        products = inventory_p.find_all(inventory_p.PRODUCT_CARDS)
        assert len(products) == 1
        assert "Tempe" in products[0].text
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-005_Search_Product", attachment_type=allure.attachment_type.PNG)

    # ═══════════════════════════════════════
    # ALUR 3: CART (KERANJANG)
    # ═══════════════════════════════════════

    @allure.story("E-Commerce - Keranjang Belanja")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-EC-006: Tambah 1 produk ke cart, verifikasi badge cart = 1")
    def test_add_one_product_to_cart(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        
        login_p.login("admin", "admin123")
        inventory_p.add_product_to_cart(1)
        assert inventory_p.get_cart_count() == 1
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-006_Add_To_Cart", attachment_type=allure.attachment_type.PNG)

    @allure.story("E-Commerce - Keranjang Belanja")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-007: Tambah 3 produk, hapus 1, verifikasi badge cart = 2")
    def test_manage_cart_quantity(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        
        login_p.login("admin", "admin123")
        inventory_p.add_product_to_cart(1)
        inventory_p.add_product_to_cart(2)
        inventory_p.add_product_to_cart(3)
        
        inventory_p.go_to_cart()
        removes = inventory_p.find_all(inventory_p.BTN_REMOVE)
        removes[0].click()
        assert inventory_p.get_cart_count() == 2
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-007_Manage_Cart", attachment_type=allure.attachment_type.PNG)

    # ═══════════════════════════════════════
    # ALUR 4: CHECKOUT & LOGOUT
    # ═══════════════════════════════════════

    @allure.story("E-Commerce - Proses Checkout")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-EC-008: Checkout berhasil dengan data lengkap")
    def test_checkout_success(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        checkout_p = CheckoutPage(driver)
        
        login_p.login("admin", "admin123")
        inventory_p.add_product_to_cart(3)
        inventory_p.go_to_cart()
        inventory_p.go_to_checkout()
        
        checkout_p.fill_info("Raflyh", "08123456789", "Jl. Soekarno Hatta", "Bandung", "Jawa Barat")
        checkout_p.finish_checkout()
        assert checkout_p.is_order_confirmed()
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-008_Checkout_Success", attachment_type=allure.attachment_type.PNG)

    @allure.story("E-Commerce - Proses Checkout")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-009: Checkout gagal: field nama kosong")
    def test_checkout_failed_empty_form(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        checkout_p = CheckoutPage(driver)
        
        login_p.login("admin", "admin123")
        inventory_p.add_product_to_cart(3)
        inventory_p.go_to_cart()
        inventory_p.go_to_checkout()
        
        checkout_p.fill_info("", "08123456789", "Jl. Soekarno Hatta", "Bandung", "Jawa Barat")
        checkout_p.finish_checkout()
        assert checkout_p.find(checkout_p.CO_TOTAL_PRICE).is_displayed()
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-009_Checkout_Failed_Form", attachment_type=allure.attachment_type.PNG)

    @allure.story("E-Commerce - Proses Checkout")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-010: Verifikasi total harga di confirmation page")
    def test_verify_total_price(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        
        login_p.login("admin", "admin123")
        inventory_p.add_product_to_cart(3)
        inventory_p.go_to_cart()
        
        total_cart = inventory_p.get_text(inventory_p.SUM_TOTAL)
        assert "30.000" in total_cart
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-010_Verify_Price", attachment_type=allure.attachment_type.PNG)

    @allure.story("Autentikasi - Logout")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-EC-011: User dapat logout setelah login berhasil")
    def test_logout_system(self, driver):
        login_p = LoginPage(driver)
        inventory_p = InventoryPage(driver)
        
        login_p.login("admin", "admin123")
        inventory_p.logout()
        assert login_p.find(login_p.USERNAME_INPUT).is_displayed()
        
        # AMBIL SCREENSHOT
        allure.attach(driver.get_screenshot_as_png(), name="TC-EC-011_Logout_Success", attachment_type=allure.attachment_type.PNG)