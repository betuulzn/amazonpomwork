from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from .base_page import BasePage
import time


class HomePage(BasePage):
    URL = "https://www.amazon.com"

    SEARCH_BOX = (By.ID, "twotabsearchtextbox")
    SEARCH_BUTTON = (By.ID, "nav-search-submit-button")
    NAV_LOGO = (By.ID, "nav-logo")
    ACCOUNT_LIST = (By.ID, "nav-link-accountList")
    NAV_FLYOUT = (By.ID, "nav-flyout-accountList")

    def open(self):
        self.driver.get(self.URL)

    def is_home_page(self):
        return self.is_visible(*self.NAV_LOGO)

    def go_to_sign_in(self):
        self.driver.get(
            "https://www.amazon.com/ap/signin?openid.pape.max_auth_age=0"
            "&openid.return_to=https%3A%2F%2Fwww.amazon.com%2F"
            "&openid.identity=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select"
            "&openid.assoc_handle=usflex&openid.mode=checkid_setup"
            "&openid.claimed_id=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select"
            "&openid.ns=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0"
        )

    def search(self, keyword):
        self.type(*self.SEARCH_BOX, keyword)
        self.click(*self.SEARCH_BUTTON)

    def go_to_wish_list(self):
        """Hover over Account & Lists → click Wish List in flyout."""
        account_list = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.ACCOUNT_LIST)
        )
        ActionChains(self.driver).move_to_element(account_list).perform()
        time.sleep(2)

        # Try clicking the "Wish List" link in the flyout
        # The flyout contains links; "Wish List" item goes to /hz/wishlist/ls
        try:
            wish_link = WebDriverWait(self.driver, 8).until(
                EC.element_to_be_clickable((By.XPATH,
                    "//div[@id='nav-al-wishlist']//a[contains(@href,'wishlist') "
                    "and not(contains(@href,'create')) and not(contains(@href,'registry'))]"
                    " | //div[@id='nav-flyout-accountList']//a[contains(.,'Wish List')]"
                ))
            )
            wish_link.click()
        except Exception:
            # Fallback: navigate directly to the wishlist hub
            self.driver.get("https://www.amazon.com/hz/wishlist/ls")
        time.sleep(2)
