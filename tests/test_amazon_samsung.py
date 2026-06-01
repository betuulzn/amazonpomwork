import logging
import time

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from pages.wish_list_page import WishListPage

logger = logging.getLogger(__name__)

EMAIL = "maintestbetty@gmail.com"
PASSWORD = "maintest9106636"
SEARCH_KEYWORD = "samsung"
WISH_LIST_NAME = "Wish List"


class TestAmazonSamsungFlow:

    def test_amazon_samsung_flow(self, driver):
        logger.info("Amazon ana sayfası açılıyor")
        home = HomePage(driver)
        home.open()
        assert home.is_home_page(), "Amazon ana sayfa açılmadı"

        logger.info("Giriş sayfasına yönlendiriliyor")
        home.go_to_sign_in()

        logger.info(f"'{EMAIL}' hesabıyla giriş yapılıyor")
        login = LoginPage(driver)
        login.login(EMAIL, PASSWORD, otp_wait_seconds=60)
        login.wait_for_login_complete()
        assert "signin" not in driver.current_url.lower(), "Giriş başarısız"

        logger.info(f"'{SEARCH_KEYWORD}' anahtar kelimesiyle arama yapılıyor")
        home.search(SEARCH_KEYWORD)
        results = SearchResultsPage(driver)
        assert results.has_results_for(SEARCH_KEYWORD), \
            f"'{SEARCH_KEYWORD}' için arama sonucu bulunamadı"

        logger.info("Arama sonuçlarının 2. sayfasına geçiliyor")
        results.go_to_page_2()
        time.sleep(2)
        assert results.is_page_2(), "Arama sonuçlarının 2. sayfasına geçilemedi"

        logger.info("3. ürün sayfası açılıyor")
        results.click_product_at_index(3)
        time.sleep(2)

        product = ProductPage(driver)
        title = product.get_title()
        logger.info(f"Ürün başlığı alındı: {title[:80]}")

        logger.info(f"Ürün '{WISH_LIST_NAME}' listesine ekleniyor")
        product.add_to_wish_list(WISH_LIST_NAME)
        driver.execute_script("window._productTitle = arguments[0];", title)

        logger.info("İstek listesi sayfasına gidiliyor")
        home = HomePage(driver)
        home.go_to_wish_list()
        time.sleep(2)

        wish = WishListPage(driver)
        wish.open_wish_list_named(WISH_LIST_NAME)
        assert wish.is_wish_list_page(), \
            f"Wish List sayfası açılmadı. URL: {driver.current_url}"

        logger.info("Ürünün istek listesinde olup olmadığı kontrol ediliyor")
        assert wish.has_items(), "Wish List boş — ürün eklenemedi"

        count_before = wish.get_item_count()
        logger.info(f"Silme öncesi istek listesindeki ürün sayısı: {count_before}")

        logger.info("İstek listesindeki ilk ürün siliniyor")
        wish.delete_first_item()

        logger.info("Ürünün listeden silindiği doğrulanıyor")
        assert wish.item_count_decreased(count_before), \
            "Ürün hâlâ listede görünüyor — silme başarısız"
        logger.info("Ürün başarıyla istek listesinden silindi")
