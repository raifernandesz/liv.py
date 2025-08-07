
from selenium import webdriver
from selenium.webdriver.common.by import By

import time 
time.sleep(9)


navegador = webdriver.Chrome()
navegador.get("https://books.toscrape.com")


titulos = navegador.find_elements(By.CSS_SELECTOR, ".product_pod h3 a")
precos = navegador.find_elements(By.CLASS_NAME, "price_color")


for i in range(1):
    nome = titulos[i].get_attribute("title")
    preco = precos[i].text
    print(f"{nome} - {preco}")


navegador.quit()









