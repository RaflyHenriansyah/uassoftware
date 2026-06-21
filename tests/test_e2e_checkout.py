import allure
import pytest
from selenium.webdriver.common.by import By
from pages.login_page      import LoginPage
from pages.inventory_page  import InventoryPage
from pages.checkout_page   import CheckoutPage

@allure.epic("UAS Software Testing & Quality Assurance")
@allure.feature('E-Commerce Flow')
@allure.story('End-to-End Purchase')
class TestE2ECheckout:

    @allure.title('TC-EC-012: Alur Penuh: Login → Add Cart → Checkout → Logout')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_full_purchase_flow(self, driver):
        
        # STEP 1: Login
        with allure.step('1. Login sebagai user1'):
            login = LoginPage(driver)
            login.login('user1', 'pass123')

        # STEP 2: Add to Cart
        with allure.step('2. Tambahkan produk ke cart dan verifikasi'):
            inv = InventoryPage(driver)
            inv.add_product_to_cart(1) # Menambahkan Kopi Arabika
            assert inv.get_cart_count() == 1, 'Badge keranjang harus bernilai 1'

        # STEP 3: Checkout
        with allure.step('3. Isi form pengiriman dan proses checkout'):
            inv.go_to_cart()
            inv.go_to_checkout()
            
            checkout = CheckoutPage(driver)
            # Menyesuaikan form TokoKita: Nama, No Telp, Alamat, Kota, Provinsi
            checkout.fill_info('Budi Santoso', '08987654321', 'Buah Batu', 'Bandung', 'Jawa Barat')
            checkout.finish_checkout()

        # STEP 4: Verifikasi & Screenshot
        with allure.step('4. Verifikasi order berhasil dan ambil screenshot'):
            assert checkout.is_order_confirmed(), 'Order harus terkonfirmasi dengan ikon sukses'
            
            # Otomatis melampirkan screenshot ke dalam dokumen Allure Report
            allure.attach(
                driver.get_screenshot_as_png(),
                name='order_confirmed_tokokita',
                attachment_type=allure.attachment_type.PNG
            )

        # STEP 5: Kembali ke Toko & Logout
        with allure.step('5. Kembali ke toko dan melakukan logout sistem'):
            driver.find_element(By.ID, "btn-back-shop").click()
            inv.logout()
            assert login.find(login.USERNAME_INPUT).is_displayed(), 'Harus kembali ke halaman login'