import time
import numpy as np
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# तुमचे credentials
NAUKRI_EMAIL = "sarangshirke1999@gmail.com"
NAUKRI_PASSWORD = "Sarang@123"
RESUME_PATH = r"F:\resume\Sarang_shirke(DA).pdf"

def update_resume():
    # Chrome driver सुरू करा
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    try:
        # 1. Login Page
        driver.get("https://www.naukri.com/nlogin/login")
        time.sleep(3)

        driver.find_element(By.ID, "usernameField").send_keys(NAUKRI_EMAIL)
        driver.find_element(By.ID, "passwordField").send_keys(NAUKRI_PASSWORD)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        time.sleep(5)

        # 2. Profile page
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(5)

        # 3. Resume Upload (selector change करावा लागू शकतो UI नुसार)
        upload_btn = driver.find_element(By.ID, "attachCV")
        upload_btn.send_keys(RESUME_PATH)

        time.sleep(10)  # upload होईपर्यंत थांबा
        print("✅ Resume updated successfully!")

    except Exception as e:
        print("❌ Error:", e)

    finally:
        driver.quit()


# Run every hour (loop)
if __name__ == "__main__":
    while True:
        update_resume()
        print("⏳ पुन्हा 1 तासाने चालेल...")
        time.sleep(18000)  # 1 hour = 3600 sec
