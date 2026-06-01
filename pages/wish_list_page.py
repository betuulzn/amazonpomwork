from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import time


class WishListPage(BasePage):
    # Wish list hub (list of lists) selectors
    LIST_LINKS = (By.XPATH,
        "//ul[@id='lists-items']//a | "
        "//div[contains(@class,'wl-list-view')]//a | "
        "//h2[contains(@class,'wl-list-view-title')]//a"
    )
    # Individual list item selectors
    ITEM_ROWS = (By.XPATH,
        "//ul[@id='g-items']//li | //li[contains(@id,'item_')] | "
        "//div[@id='wishlist-page-datadiv']//li"
    )
    DELETE_BTN = (By.XPATH,
        "//button[contains(@name,'submit.delete')] | "
        "//a[contains(@id,'itemAction_delete')] | "
        "//input[contains(@name,'submit.delete')]"
    )
    ITEM_NAMES = (By.XPATH,
        "//span[@id[starts-with(.,'itemName_')]] | "
        "//a[@id[starts-with(.,'itemName_')]]"
    )

    def open_wish_list_named(self, list_name="Wish List"):
        """On the lists hub page, click the list with the given name."""
        try:
            link = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH,
                    f"//a[contains(.,'{list_name}')] | //h2[contains(.,'{list_name}')]//a"
                ))
            )
            link.click()
            time.sleep(2)
        except Exception:
            pass  # Already on the list page

    def has_items(self):
        time.sleep(2)
        items = self.driver.find_elements(*self.ITEM_ROWS)
        return len(items) > 0

    def get_item_count(self):
        time.sleep(1)
        return len(self.driver.find_elements(*self.ITEM_ROWS))

    def is_product_visible(self, keyword=""):
        time.sleep(1)
        if keyword:
            src = self.driver.page_source
            return keyword.lower() in src.lower()
        return self.has_items()

    def delete_first_item(self):
        delete_btns = WebDriverWait(self.driver, 15).until(
            EC.presence_of_all_elements_located(self.DELETE_BTN)
        )
        first_btn = delete_btns[0]
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", first_btn)
        self.driver.execute_script("arguments[0].click();", first_btn)

        # Confirm if a confirmation dialog appears
        try:
            confirm = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.XPATH,
                    "//input[@name='submit.deleteItem'] | "
                    "//button[contains(.,'Delete item')] | "
                    "//span[contains(.,'Delete item')]//ancestor::button"
                ))
            )
            confirm.click()
        except Exception:
            pass
        time.sleep(3)

    def is_wish_list_page(self):
        url = self.driver.current_url
        return any(k in url for k in ["wishlist", "hz/wishlist", "registry"])

    def item_count_decreased(self, previous_count):
        time.sleep(2)
        current = self.get_item_count()
        if current < previous_count:
            return True
        # Also check for empty list message
        empty = self.driver.find_elements(By.XPATH,
            "//*[contains(text(),'Your list is empty') or contains(text(),'No items')]"
        )
        return len(empty) > 0
