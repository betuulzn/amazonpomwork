import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from pages.wish_list_page import WishListPage

EMAIL = "maintestbetty@gmail.com"
PASSWORD = "maintest9106636"
SEARCH_KEYWORD = "samsung"
WISH_LIST_NAME = "Wish List"


class TestAmazonSamsungFlow:

    def test_01_home_page_opens(self, driver):
        home = HomePage(driver)
        home.open()
        assert home.is_home_page(), "Amazon ana sayfa açılmadı"

    def test_02_login(self, driver):
        home = HomePage(driver)
        home.go_to_sign_in()

        login = LoginPage(driver)
        login.login(EMAIL, PASSWORD, otp_wait_seconds=60)

        WebDriverWait(driver, 20).until(
            lambda d: "signin" not in d.current_url.lower()
        )
        assert "signin" not in driver.current_url.lower(), "Giriş başarısız"

    def test_03_search_samsung(self, driver):
        home = HomePage(driver)
        home.search(SEARCH_KEYWORD)

        results = SearchResultsPage(driver)
        assert results.has_results_for(SEARCH_KEYWORD), \
            f"'{SEARCH_KEYWORD}' için arama sonucu bulunamadı"

    def test_04_go_to_page_2(self, driver):
        results = SearchResultsPage(driver)
        results.go_to_page_2()
        time.sleep(2)
        assert results.is_page_2(), "Arama sonuçlarının 2. sayfasına geçilemedi"

    def test_05_open_third_product_and_add_to_list(self, driver):
        results = SearchResultsPage(driver)
        results.click_product_at_index(3)
        time.sleep(2)

        product = ProductPage(driver)
        title = product.get_title()
        print(f"\nÜrün: {title[:80]}")

        product.add_to_wish_list(WISH_LIST_NAME)
        print(f"'{WISH_LIST_NAME}' listesine eklendi")

        # Store title for later steps
        driver.execute_script("window._productTitle = arguments[0];", title)

    def test_06_open_wish_list(self, driver):
        home = HomePage(driver)
        home.go_to_wish_list()
        time.sleep(2)

        # If we're on the lists hub, open the Wish List
        wish = WishListPage(driver)
        wish.open_wish_list_named(WISH_LIST_NAME)

        current_url = driver.current_url
        assert any(k in current_url for k in ["wishlist", "hz/wishlist", "registry"]), \
            f"Wish List sayfası açılmadı. URL: {current_url}"

    def test_07_verify_product_in_wish_list(self, driver):
        wish = WishListPage(driver)
        assert wish.has_items(), "Wish List boş — ürün eklenemedi"

    def test_08_delete_product_from_wish_list(self, driver):
        wish = WishListPage(driver)
        count_before = wish.get_item_count()
        print(f"\nSilmeden önce ürün sayısı: {count_before}")
        wish.delete_first_item()

    def test_09_verify_product_removed(self, driver):
        wish = WishListPage(driver)
        time.sleep(2)

        items = driver.find_elements(By.XPATH,
            "//ul[@id='g-items']//li | //li[contains(@id,'item_')]"
        )
        empty_msg = driver.find_elements(By.XPATH,
            "//*[contains(text(),'Your list is empty') or contains(text(),'No items')]"
        )
        assert len(items) == 0 or len(empty_msg) > 0, \
            "Ürün hâlâ listede görünüyor — silme başarısız"
        print("\nÜrün başarıyla listeden silindi")
