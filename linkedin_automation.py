from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Setup driver
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Step 1: Open LinkedIn login page
    driver.get("https://www.linkedin.com/login")

    # Step 2: Enter credentials
    driver.find_element(By.ID, "username").send_keys("sahanaharish1594@gmail.com")
    driver.find_element(By.ID, "password").send_keys("saanuharish@1594")

    # Step 3: Click login
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Step 4: Wait for home page (explicit wait)
    WebDriverWait(driver, 10).until(
        EC.url_contains("feed")
    )

    print("✅ Login Successful")

    # Step 5: Wait for posts to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class,'feed-shared-update')]"))
    )

    # Step 6: Capture posts
    posts = driver.find_elements(By.XPATH, "//div[contains(@class,'feed-shared-update')]")

    print("\n🔥 Top 5 Posts:\n")

    for i in range(min(5, len(posts))):
        print(f"Post {i+1}:")
        print(posts[i].text[:300])  # limit text
        print("---------------")

except Exception as e:
    print("❌ Login Failed or Error Occurred")
    driver.save_screenshot("error.png")

finally:
    time.sleep(5)
    driver.quit()