from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demowebshop.tricentis.com/")

    # div
    div = driver.find_element(By.TAG_NAME, "div")
    div_1 = driver.find_element(By.CSS_SELECTOR, ".header-menu")

    # ul
    ul = driver.find_element(By.TAG_NAME, "ul")
    ul_1 = driver.find_element(By.CSS_SELECTOR, ".list")

    # li
    li = driver.find_element(By.TAG_NAME, "li")
    li_1 = driver.find_element(By.CSS_SELECTOR, ".inactive")

    # a
    a = driver.find_element(By.TAG_NAME, "a")
    a_1 = driver.find_element(By.CSS_SELECTOR, ".ico-register")

    # h2
    h2 = driver.find_element(By.TAG_NAME, "h2")
    h2_1 = driver.find_element(By.CSS_SELECTOR, ".product-title")

    # strong
    strong = driver.find_element(By.TAG_NAME, "strong")
    strong_1 = driver.find_element(By.CSS_SELECTOR, ".poll-display-text")

    # span
    span = driver.find_element(By.TAG_NAME, "span")
    span_1 = driver.find_element(By.CSS_SELECTOR, ".cart-label")

finally:
    driver.quit()