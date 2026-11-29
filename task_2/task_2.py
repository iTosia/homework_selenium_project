from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demowebshop.tricentis.com/")

    # By: ID
    top_cart_link = driver.find_element(By.ID, "topcartlink")
    flyout_cart = driver.find_element(By.ID, "flyout-cart")
    small_search_terms = driver.find_element(By.ID, "small-searchterms")
    newsletter_subscribe_block = driver.find_element(By.ID, "newsletter-subscribe-block")
    newsletter_subscribe_button = driver.find_element(By.ID, "newsletter-subscribe-button")
    poll_block_1 = driver.find_element(By.ID, "poll-block-1")
    poll_answers_1 = driver.find_element(By.ID, "pollanswers-1")
    poll_answers_2 = driver.find_element(By.ID, "pollanswers-2")
    poll_answers_3 = driver.find_element(By.ID, "pollanswers-3")
    poll_answers_4 = driver.find_element(By.ID, "pollanswers-4")

    # By: Class
    header = driver.find_element(By.CLASS_NAME, "header")
    header_logo = driver.find_element(By.CLASS_NAME, "header-logo")
    header_links_wrapper = driver.find_element(By.CLASS_NAME, "header-links-wrapper")
    search_box = driver.find_element(By.CLASS_NAME, "search-box")
    ico_register = driver.find_element(By.CLASS_NAME, "ico-register")
    ico_login = driver.find_element(By.CLASS_NAME, "ico-login")
    ico_cart = driver.find_element(By.CLASS_NAME, "ico-cart")
    cart_label = driver.find_element(By.CLASS_NAME, "cart-label")
    cart_qty = driver.find_element(By.CLASS_NAME, "cart-qty")
    ico_wishlist = driver.find_element(By.CLASS_NAME, "ico-wishlist")

    # By: Attribute
    # ->

    # By: Name
    # By: XPATH

finally:
    driver.quit()