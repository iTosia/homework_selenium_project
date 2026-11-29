from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demowebshop.tricentis.com/")

    # By: TAG_NAME
    img = driver.find_element(By.TAG_NAME, "img")
    ul = driver.find_element(By.TAG_NAME, "ul")
    li = driver.find_element(By.TAG_NAME, "li")
    span = driver.find_element(By.TAG_NAME, "span")
    a = driver.find_element(By.TAG_NAME, "a")
    form = driver.find_element(By.TAG_NAME, "form")
    strong = driver.find_element(By.TAG_NAME, "strong")
    h2 = driver.find_element(By.TAG_NAME, "h2")
    h3 = driver.find_element(By.TAG_NAME, "h3")
    label = driver.find_element(By.TAG_NAME, "label")

    # By: CSS selectors
    master_wrapper_page = driver.find_element(By.CSS_SELECTOR, ".master-wrapper-page")
    master_wrapper_content = driver.find_element(By.CSS_SELECTOR, ".master-wrapper-content")
    header_menu = driver.find_element(By.CSS_SELECTOR, ".header-menu")
    list_element = driver.find_element(By.CSS_SELECTOR, ".list")
    inactive = driver.find_element(By.CSS_SELECTOR, ".inactive")
    ico_register = driver.find_element(By.CSS_SELECTOR, ".ico-register")
    product_title = driver.find_element(By.CSS_SELECTOR, ".product-title")
    poll_display_text = driver.find_element(By.CSS_SELECTOR, ".poll-display-text")
    cart_label = driver.find_element(By.CSS_SELECTOR, ".cart-label")
    footer = driver.find_element(By.CSS_SELECTOR, ".footer")

finally:
    driver.quit()