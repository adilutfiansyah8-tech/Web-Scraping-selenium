import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import pandas as pd

service = Service("chromedriver.exe")
driver = webdriver.Chrome(service=service)

print("\n=== WEB SCRAPING DENGAN SELENIUM ===")

semua_data = []

for halaman in range(1, 11):
    url = f"http://quotes.toscrape.com/page/{halaman}/"
    driver.get(url)
    time.sleep(2)

    # quotes = driver.find_elements(By.CSS_SELECTOR, "div.quote")
    quotes = driver.find_elements(By.CSS_SELECTOR, "div.quote")
    print(f"✓ Halaman {halaman} - {len(quotes)} Quotes telah ditemukan!")

    for quote in quotes:
        teks = quote.find_element(By.CSS_SELECTOR, "span.text").text
        penulis = quote.find_element(By.CSS_SELECTOR, "small.author").text
        semua_data.append({"Quotes": teks, "Penulis": penulis})

driver.quit()

df = pd.DataFrame(semua_data)
df.to_excel("hasil_selenium.xlsx", index=False, engine="openpyxl")
print(f"\n✓ Total {len(semua_data)} quotes berhasil disimpan!")

# Bedanya sama BeautifulSoup:                     Seleniumsoup
# BeautifulSoup.select("div.quote")               driver.find_elements(By.CSS_SELECTOR, "div.quote")
# tag.find("span").text Tidak buka browser        element.find_element(By.CSS_SELECTOR, "span").textBuka browser beneran