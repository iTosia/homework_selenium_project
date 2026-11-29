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

    # By: Name
    search_input = driver.find_element(By.NAME, "q")
    newsletter_email_input = driver.find_element(By.NAME, "NewsletterEmail")
    input_poll_answers_1 = driver.find_element(By.NAME, "pollanswers-1")
    input_poll_answers_2 = driver.find_element(By.NAME, "pollanswers-2")
    input_poll_answers_3 = driver.find_element(By.NAME, "pollanswers-3")
    input_poll_answers_4 = driver.find_element(By.NAME, "pollanswers-4")

    # By: Attribute
    search_store_input = driver.find_element(By.CSS_SELECTOR, "[value='Search store']")
    register = driver.find_element(By.CSS_SELECTOR, "[href='/register']")
    login = driver.find_element(By.CSS_SELECTOR, "[href='/login']")
    cart = driver.find_element(By.CSS_SELECTOR, "[href='/cart']")
    wishlist = driver.find_element(By.CSS_SELECTOR, "[href='/wishlist']")
    view_all = driver.find_element(By.CSS_SELECTOR, "[href='/producttag/all']")
    vote_btn = driver.find_element(By.CSS_SELECTOR, "[value='Vote']")

    # By: XPATH
    inputs = driver.find_elements(By.XPATH, "//input")
    parent_div = driver.find_element(By.XPATH, "//h2/parent::div")
    title_div = driver.find_element(By.XPATH, "//div[@class='title']")
    top_cart_link_element = driver.find_element(By.XPATH, "//*[@id='topcartlink']")
    text_input = driver.find_element(By.XPATH, "//*[@type='text']")
    nice_link = driver.find_element(By.XPATH, "//*[@href='/producttag/1/nice']")
    radio_btns = driver.find_elements(By.XPATH, "//input[@type='radio']")

finally:
    driver.quit()