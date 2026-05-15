from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import time


class ProductPage(BasePage):
    ADD_TO_LIST_BTN = (By.ID, "add-to-wishlist-button-submit")
    DIALOG = (By.XPATH, "//div[@role='dialog'][.//h4[contains(.,'Add to a List') or contains(.,'Add to List')]]")
    LIST_NAME_INPUT = (By.ID, "list-name")
    PRODUCT_TITLE = (By.ID, "productTitle")

    def get_title(self):
        try:
            return self.find(*self.PRODUCT_TITLE).text.strip()
        except Exception:
            return self.driver.title

    def add_to_wish_list(self, list_name="Wish List"):
        # Click Add to List button
        btn = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.ADD_TO_LIST_BTN)
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
        self.driver.execute_script("arguments[0].click();", btn)

        # Wait for dialog
        dialog = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.DIALOG)
        )
        time.sleep(1)

        # Check if the desired list already exists as a clickable option
        existing = dialog.find_elements(By.XPATH,
            f".//a[contains(.,'{list_name}')] | .//button[contains(.,'{list_name}')] | "
            f".//span[contains(@class,'wl-item') and contains(.,'{list_name}')]"
        )
        if existing:
            self.driver.execute_script("arguments[0].click();", existing[0])
            time.sleep(2)
            return

        # Otherwise create a new list with the given name
        name_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.LIST_NAME_INPUT)
        )
        name_input.clear()
        name_input.send_keys(list_name)
        time.sleep(0.3)

        # Click the create/submit button (NOT the cancel button)
        # Cancel is inside span#wl-create-list-cancel, so exclude it
        create_btn = dialog.find_element(By.XPATH,
            ".//input[@type='submit' and not(ancestor::span[@id='wl-create-list-cancel']) "
            "and not(ancestor::span[contains(@class,'cancel')])]"
        )
        self.driver.execute_script("arguments[0].click();", create_btn)
        time.sleep(3)
