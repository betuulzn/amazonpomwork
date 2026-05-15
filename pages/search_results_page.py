from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import time


class SearchResultsPage(BasePage):
    PRODUCT_LIST = (By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
    PAGE_2_LINK = (By.XPATH,
        "//a[contains(@class,'s-pagination-item') and normalize-space(text())='2']"
    )
    CURRENT_PAGE = (By.XPATH, "//span[contains(@class,'s-pagination-selected')]")

    def has_results_for(self, keyword):
        try:
            results = WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located(self.PRODUCT_LIST)
            )
            return len(results) > 0
        except Exception:
            return False

    def go_to_page_2(self):
        btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PAGE_2_LINK)
        )
        btn.click()

    def is_page_2(self):
        try:
            selected = self.find(*self.CURRENT_PAGE)
            return selected.text.strip() == "2"
        except Exception:
            return "page=2" in self.driver.current_url

    def click_product_at_index(self, index=3):
        """Click the Nth product card (1-based) — navigates to product detail page."""
        products = WebDriverWait(self.driver, 15).until(
            EC.presence_of_all_elements_located(self.PRODUCT_LIST)
        )
        target = products[index - 1]
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", target)
        time.sleep(0.5)

        # Find the first normal product link (not sponsored overlay)
        link = target.find_element(By.XPATH,
            ".//a[@class[contains(.,'a-link-normal s-no-outline')]] | "
            ".//a[contains(@href,'/dp/') and contains(@class,'a-link-normal')]"
        )
        product_url = link.get_attribute("href")
        self.driver.get(product_url)
