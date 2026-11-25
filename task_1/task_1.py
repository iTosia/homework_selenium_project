from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demowebshop.tricentis.com/")

    # div
    div = driver.find_element(By.TAG_NAME, "div")
    div_1 = driver.find_element(By.CSS_SELECTOR, "div")

    # ul
    ul = driver.find_element(By.TAG_NAME, "ul")
    ul_1 = driver.find_element(By.CSS_SELECTOR, "ul")

    # li
    li = driver.find_element(By.TAG_NAME, "li")
    li_1 = driver.find_element(By.CSS_SELECTOR, "li")

    # a
    a = driver.find_element(By.TAG_NAME, "a")
    a_1 = driver.find_element(By.CSS_SELECTOR, "a")

    # h2
    h2 = driver.find_element(By.TAG_NAME, "h2")
    h2_1 = driver.find_element(By.CSS_SELECTOR, "h2")

    # h3
    h3 = driver.find_element(By.TAG_NAME, "h3")
    h3_1 = driver.find_element(By.CSS_SELECTOR, "h3")

    # strong
    strong = driver.find_element(By.TAG_NAME, "strong")
    strong_1 = driver.find_element(By.CSS_SELECTOR, "strong")

    # label
    label = driver.find_element(By.TAG_NAME, "label")
    label_1 = driver.find_element(By.CSS_SELECTOR, "label")

    # p
    p = driver.find_element(By.TAG_NAME, "p")
    p_1 = driver.find_element(By.CSS_SELECTOR, "p")

    # span
    span = driver.find_element(By.TAG_NAME, "span")
    span_1 = driver.find_element(By.CSS_SELECTOR, "span")

    print('Driver work is finished')
finally:
    driver.quit()