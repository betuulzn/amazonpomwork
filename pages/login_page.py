from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import time


class LoginPage(BasePage):
    # Email sayfası
    EMAIL_FIELD = (By.ID, "ap_email_login")
    CONTINUE_BUTTON = (By.XPATH, "//input[@type='submit']")

    # Şifre sayfası
    PASSWORD_FIELD = (By.ID, "ap_password")
    SIGN_IN_BUTTON = (By.ID, "signInSubmit")

    # OTP
    OTP_FIELD = (By.ID, "auth-mfa-otpcode")

    def login(self, email, password, otp_wait_seconds=60):
        # Email alanını bekle ve yaz
        email_el = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(self.EMAIL_FIELD)
        )
        email_el.click()
        email_el.clear()
        email_el.send_keys(email)
        time.sleep(0.5)

        # Continue (submit input)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

        # Şifre alanını bekle ve yaz
        password_el = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(self.PASSWORD_FIELD)
        )
        password_el.click()
        password_el.clear()
        password_el.send_keys(password)
        time.sleep(0.5)

        # Sign In
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.SIGN_IN_BUTTON)
        ).click()

        # OTP ekranı gelirse bekle
        try:
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located(self.OTP_FIELD)
            )
            print(f"\n[OTP GEREKLİ] {otp_wait_seconds} saniye içinde OTP kodunu tarayıcıya girin...")
            WebDriverWait(self.driver, otp_wait_seconds).until(
                EC.invisibility_of_element_located(self.OTP_FIELD)
            )
        except Exception:
            pass

    def wait_for_login_complete(self, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            lambda d: "signin" not in d.current_url.lower()
        )
