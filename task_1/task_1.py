from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

def compare_of_elements(tag_name, css_selector):
    elements_by_tag = driver.find_elements(By.TAG_NAME, tag_name)
    elements_by_css = driver.find_elements(By.CSS_SELECTOR, css_selector)

    print(f"Elements of '{tag_name}' found by TAG_NAME:", len(elements_by_tag))
    print(f"Elements of '{css_selector}' found by CSS_SELECTOR:", len(elements_by_css))

    print("Results are equal:", len(elements_by_tag) == len(elements_by_css))
    print('-'*50) # separator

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

    # Comparison: TAG_NAME vs CSS_SELECTOR
    compare_of_elements("img", "img")
    compare_of_elements("ul", "ul")
    compare_of_elements("li", "li")
    compare_of_elements("span", "span")
    compare_of_elements("h2", "h2")


finally:
    driver.quit()