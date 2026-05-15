# Amazon POM Work — Selenium Test Otomasyonu

Bu proje, Amazon.com üzerinde uçtan uca (end-to-end) bir kullanıcı akışını otomatik olarak test eden, **Page Object Model (POM)** tasarım deseniyle yazılmış bir Selenium + Pytest otomasyon frameworküdür.

---

## Test Senaryosu

Otomasyon aşağıdaki adımları sırayla gerçekleştirir:

| # | Adım | Test Metodu |
|---|------|-------------|
| 1 | Amazon ana sayfasının açıldığını doğrula | `test_01_home_page_opens` |
| 2 | Kullanıcı adı ve şifre ile giriş yap | `test_02_login` |
| 3 | "Samsung" arama yap ve sonuçların geldiğini doğrula | `test_03_search_samsung` |
| 4 | Arama sonuçlarının 2. sayfasına geç | `test_04_go_to_page_2` |
| 5 | Listeden 3. ürünü aç ve Wish List'e ekle | `test_05_open_third_product_and_add_to_list` |
| 6 | Navigasyondan Wish List sayfasına git | `test_06_open_wish_list` |
| 7 | Ürünün Wish List'te göründüğünü doğrula | `test_07_verify_product_in_wish_list` |
| 8 | Wish List'teki ilk ürünü sil | `test_08_delete_product_from_wish_list` |
| 9 | Ürünün listeden kalktığını doğrula | `test_09_verify_product_removed` |

---

## Proje Yapısı

```
amazonpomwork/
├── conftest.py              # Pytest fixture'ları (WebDriver kurulumu)
├── requirements.txt         # Bağımlılıklar
├── pages/                   # Page Object sınıfları
│   ├── base_page.py         # Tüm sayfaların miras aldığı temel sınıf
│   ├── home_page.py         # Ana sayfa (arama, navigasyon, giriş yönlendirme)
│   ├── login_page.py        # Giriş sayfası (email ve şifre)
│   ├── search_results_page.py  # Arama sonuçları sayfası
│   ├── product_page.py      # Ürün detay sayfası (Wish List'e ekleme)
│   └── wish_list_page.py    # Wish List sayfası (görüntüleme ve silme)
└── tests/
    └── test_amazon_samsung.py  # Ana test dosyası
```

---

## Mimari: Page Object Model (POM)

**POM**, her web sayfasını ayrı bir Python sınıfıyla temsil eden bir tasarım desenidir. Bu sayede:

- Sayfa elementleri ve işlemler test kodundan ayrılır.
- Bir locator değiştiğinde sadece ilgili page class güncellenir, testler dokunulmaz.
- Kod tekrarı önlenir, okunabilirlik artar.

### BasePage — Temel Sınıf (`pages/base_page.py`)

Tüm page sınıflarının miras aldığı sınıftır. Selenium'un tekrar eden işlemlerini merkezi bir noktada toplar.

```python
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)  # 20 saniye explicit wait

    def find(self, by, locator):        # Element gelene kadar bekle
    def click(self, by, locator):       # Tıklanabilir olana kadar bekle ve tıkla
    def type(self, by, locator, text):  # Temizle ve yaz
    def is_visible(self, by, locator):  # Görünür mü? (bool döner)
```

### HomePage (`pages/home_page.py`)

- Amazon ana sayfasını açar.
- Arama kutusuna yazıp arama başlatır.
- Giriş sayfasına yönlendirir.
- "Account & Lists" menüsünü hover ile açarak Wish List'e gider; başarısız olursa doğrudan URL'ye navigate eder.

### LoginPage (`pages/login_page.py`)

- Email → Continue → Şifre → Sign In akışını yönetir.
- Her adımda explicit wait kullanarak elemanların hazır olmasını bekler.

### SearchResultsPage (`pages/search_results_page.py`)

- Arama sonuçlarının yüklenip yüklenmediğini kontrol eder.
- 2. sayfaya sayfalama linkine tıklayarak geçer.
- İstenilen sıradaki ürün kartının linkini alıp ürün detay sayfasına gider.

### ProductPage (`pages/product_page.py`)

- Ürün başlığını okur.
- "Add to List" butonuna tıklar.
- Açılan dialog'da mevcut bir listeye ekler; liste yoksa yeni liste oluşturur.

### WishListPage (`pages/wish_list_page.py`)

- Liste hub sayfasında belirtilen listeye tıklar.
- Listede ürün olup olmadığını kontrol eder.
- İlk ürünü siler, gerekirse onay dialog'unu da kapatır.
- Silme sonrası sayım veya "Your list is empty" mesajıyla doğrulama yapar.

---

## WebDriver Kurulumu (`conftest.py`)

Pytest'in `session` kapsamlı fixture'ı kullanılır; tüm testler boyunca **tek bir tarayıcı oturumu** açık kalır.

```python
@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    # navigator.webdriver özelliğini gizle — bot algılama önlemi
    dr.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    dr.implicitly_wait(5)
    yield dr
    dr.quit()  # Tüm testler bitince tarayıcıyı kapat
```

`webdriver-manager` sayesinde ChromeDriver manuel indirilmesi gerekmez; uyumlu sürüm otomatik kurulur.

---

## Kurulum ve Çalıştırma

### Gereksinimler

- Python 3.9+
- Google Chrome (güncel sürüm)

### Kurulum

```bash
# Sanal ortam oluştur ve aktive et
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Bağımlılıkları yükle
pip install -r requirements.txt
```

### Testleri Çalıştırma

```bash
# Tüm testleri sırayla çalıştır
pytest tests/ -v

# Belirli bir testi çalıştır
pytest tests/test_amazon_samsung.py::TestAmazonSamsungFlow::test_03_search_samsung -v
```

---

## Bağımlılıklar

| Paket | Versiyon | Açıklama |
|-------|----------|----------|
| `selenium` | >=4.0.0 | Tarayıcı otomasyon kütüphanesi |
| `pytest` | >=7.0.0 | Test framework'ü |
| `webdriver-manager` | >=4.0.0 | ChromeDriver otomatik kurulum |
