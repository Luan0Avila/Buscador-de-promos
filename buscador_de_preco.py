from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://www.mercadolivre.com.br")

time.sleep(5)

input_box = driver.find_element(By.ID, 'cb1-edit')

busca = input("digite sua busca: ")

input_box.send_keys(busca)
input_box.send_keys(Keys.ENTER)

promo = driver.find_elements(By.CLASS_NAME, 'poly-price__current')




