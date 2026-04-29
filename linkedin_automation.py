from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


driver = webdriver.Chrome()
driver.maximize_window()

try:
    
    driver.get("https://www.linkedin.com/login")

    
    driver.find_element(By.ID, "username").send_keys("saanu211521@gmail.com")
    driver.find_element(By.ID, "password").send_keys("saanuharish@1594")

    
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    
    WebDriverWait(driver, 10).until(
        EC.url_contains("feed")
    )

    print("✅ Login Successful")

    
    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class,'feed-shared-update')]"))
    )

    
    posts = driver.find_elements(By.XPATH, "//div[contains(@class,'feed-shared-update')]")

    print("\n🔥 Top 5 Posts:\n")

    for i in range(min(5, len(posts))):
        print(f"Post {i+1}:")
        print(posts[i].text[:300])  
        print("---------------")

except Exception as e:
    print("❌ Login Failed or Error Occurred")
    driver.save_screenshot("error.png")

finally:
    time.sleep(5)
    driver.quit()