# 🤖 Web Scraping dengan Selenium

Script Python untuk mengambil data quotes dari website secara otomatis menggunakan **Selenium WebDriver** — membuka browser Chrome secara otomatis dan mensimulasikan interaksi pengguna nyata.

---

## 📋 Deskripsi Project

Berbeda dengan `requests` + `BeautifulSoup` yang hanya membaca HTML statis, **Selenium membuka browser Chrome yang sesungguhnya** — membuatnya mampu mengakses website yang memuat data secara dinamis menggunakan JavaScript.

```
Selenium buka Chrome  →  Akses URL  →  Ambil data  →  Export Excel
```

**Target:** [quotes.toscrape.com](http://quotes.toscrape.com) — website khusus latihan scraping

---

## ✨ Fitur

- ✅ Membuka browser Chrome secara otomatis
- ✅ Scrape **100 quotes** dari 10 halaman sekaligus
- ✅ Ambil teks quote dan nama penulis
- ✅ Progress per halaman ditampilkan di terminal
- ✅ Export hasil ke file Excel (`.xlsx`)

---

## 🧠 Perbedaan Selenium vs BeautifulSoup

| Aspek | BeautifulSoup | Selenium |
|---|---|---|
| Cara kerja | Baca HTML langsung | Buka browser beneran |
| Website statis | ✅ | ✅ |
| Website dinamis (JavaScript) | ❌ | ✅ |
| Bisa klik, scroll, login | ❌ | ✅ |
| Kecepatan | Cepat | Lebih lambat |
| Kebutuhan | Tidak perlu browser | Butuh ChromeDriver |

---

## 🗂️ Struktur File

```
Web Scraping Selenium/
│
├── main.py               → Script utama (jalankan ini)
├── chromedriver.exe      → ChromeDriver (harus sama versi dengan Chrome)
├── hasil_selenium.xlsx   → Output hasil scraping (auto-generated)
└── README.md
```

---

## 🧠 Konsep yang Digunakan

### WebDriver
```python
service = Service("chromedriver.exe")
driver = webdriver.Chrome(service=service)
```
ChromeDriver adalah jembatan antara Python dan browser Chrome — Python memberi perintah, ChromeDriver yang mengeksekusi di browser.

### Navigasi ke URL
```python
driver.get(url)
time.sleep(2)  # tunggu halaman load
```
`driver.get()` sama seperti mengetik URL di address bar browser. `time.sleep()` memberi waktu halaman untuk load sepenuhnya sebelum data diambil.

### Mencari Elemen
```python
# Cari semua elemen (plural)
quotes = driver.find_elements(By.CSS_SELECTOR, "div.quote")

# Cari satu elemen di dalam elemen lain (singular)
teks = quote.find_element(By.CSS_SELECTOR, "span.text").text
```

**`find_elements`** vs **`find_element`:**
- `find_elements` → ambil semua yang cocok → return list
- `find_element` → ambil satu yang pertama → return single element

### Tutup Browser
```python
driver.quit()
```
Wajib dipanggil di akhir — menutup browser dan mengakhiri sesi WebDriver.

---

## 🔍 Penjelasan Fungsi

### `scrape_web()`
Fungsi utama yang menjalankan seluruh proses:

1. Inisialisasi ChromeDriver dan buka browser
2. Loop dari halaman 1 sampai 10
3. Navigasi ke tiap halaman dan tunggu load
4. Ambil semua elemen quote menggunakan CSS selector
5. Ekstrak teks quote dan nama penulis
6. Tampung data ke list
7. Tutup browser
8. Export data ke Excel

---

## 🚀 Cara Menjalankan

### Prasyarat

**1. Install library:**
```bash
pip install selenium pandas openpyxl
```

**2. Download ChromeDriver:**
- Cek versi Chrome: buka Chrome → titik tiga → Help → About Google Chrome
- Download ChromeDriver yang sesuai di: https://googlechromelabs.github.io/chrome-for-testing/
- Extract dan letakkan `chromedriver.exe` di folder yang sama dengan `main.py`

### Jalankan
```bash
python main.py
```

Browser Chrome akan terbuka otomatis dan mulai scraping.

---

## 💡 Contoh Output Terminal

```
=== WEB SCRAPING DENGAN SELENIUM ===

✓ Halaman 1 - 10 Quotes telah ditemukan!
✓ Halaman 2 - 10 Quotes telah ditemukan!
✓ Halaman 3 - 10 Quotes telah ditemukan!
...
✓ Halaman 10 - 10 Quotes telah ditemukan!

✓ Total 100 quotes berhasil disimpan!
```

---

## ⚠️ Catatan & Keterbatasan

- **ChromeDriver harus sesuai versi Chrome** — kalau Chrome di-update, ChromeDriver perlu diupdate juga
- **`time.sleep(2)` hardcoded** — di project nyata sebaiknya pakai `WebDriverWait` untuk menunggu elemen secara dinamis, bukan delay tetap
- **Website statis** — quotes.toscrape.com tidak butuh Selenium sebenarnya, tapi dipakai sebagai latihan. Selenium lebih berguna untuk website seperti Tokopedia, Shopee, dll yang memuat data via JavaScript
- **Tidak ada headless mode** — browser terbuka secara visual. Bisa ditambahkan `--headless` agar berjalan di background

---

## 🔧 Kemungkinan Pengembangan

- [ ] Tambahkan `WebDriverWait` sebagai pengganti `time.sleep()` yang lebih reliable
- [ ] Tambahkan headless mode agar browser tidak terlihat
- [ ] Scrape data tags tiap quote
- [ ] Tambahkan fitur login otomatis ke website yang butuh autentikasi
- [ ] Support multi-halaman dinamis (klik tombol "Next" otomatis)
- [ ] Tambahkan error handling jika halaman gagal load

---

## 🛠️ Library yang Digunakan

| Library | Versi | Fungsi |
|---|---|---|
| `selenium` | latest | Otomasi browser Chrome |
| `pandas` | 3.0.0 | Konversi data ke DataFrame |
| `openpyxl` | 3.1.5 | Export ke file Excel (.xlsx) |

---

## 👤 Author

Dibuat sebagai project portfolio Python — implementasi Web Scraping dengan Selenium WebDriver.
