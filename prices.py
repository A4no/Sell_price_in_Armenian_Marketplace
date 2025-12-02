from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

def nout_am(model):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

    try:
        driver.get("https://nout.am")
        time.sleep(2)
        try:
            search_icon = driver.find_element(By.CSS_SELECTOR, ".ammenu-search-icon")
            search_icon.click()
            time.sleep(1)
        except:
            pass

        search_box = driver.find_element(By.CSS_SELECTOR, "input#searchbox")
        search_box.clear()
        search_box.send_keys(model)
        search_box.send_keys(Keys.ENTER)
        time.sleep(2)

        prices = driver.find_elements(By.CSS_SELECTOR, "span.price, .price")
        if prices:
            return prices[0].text
        else:
            return "Price not found"

    except Exception as e:
        print("nout_am error:", e)
        return "Error"

    finally:
        driver.quit()

def mobile_center(model):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

    try:
        driver.get("https://www.mobilecentre.am")
        time.sleep(2)
        
        try:
            search_box = driver.find_element(By.CSS_SELECTOR, "input[type='search'], input[name='s']")
            search_box.clear()
            search_box.send_keys(model)
            search_box.submit()
            time.sleep(2)
        except:
            pass

        prices = driver.find_elements(By.CSS_SELECTOR, "span.price, .price, .woocommerce-Price-amount")
        if prices:
            return prices[0].text
        else:
            return "Price not found"

    except Exception as e:
        print("mobile_center error:", e)
        return "Error"

    finally:
        driver.quit()