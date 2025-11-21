import undetected_chromedriver as uc  
from selenium.webdriver.common.keys import Keys  
import time  
import pyautogui
import random
import numpy as np
import pydirectinput
# Start Chrome
driver = uc.Chrome()  
driver.maximize_window()
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
# Open the first site
url = "https://recorder.maricopa.gov/"
driver.get(url)  

time.sleep(3)  # Keep it open for a few
 
pyautogui.hotkey("ctrl", "t")    
time.sleep(2)  # Give some time for the new tab to open

# Switch to the new tab
driver.switch_to.window(driver.window_handles[1])  
driver.get(url)  # Open the same site in the new tab

time.sleep(20)  # Keep it open for a few seconds

# Locate button using PyAutoGUI
screenshot = pyautogui.screenshot()
screenshot.save("screenshot.png")
button_location = pyautogui.locateCenterOnScreen("Capture.JPG", confidence=0.9)
x, y = button_location  
pydirectinput.moveTo(x, y)
time.sleep(0.2)
pydirectinput.click()

time.sleep(8)  # Keep it open for a few seconds

# Close the new tab
driver.close()  

# Switch back to the original tab
driver.switch_to.window(driver.window_handles[0])  
print("New tab closed, switched back to original tab.")

# Refresh the page using PyAutoGUI
time.sleep(5)
pyautogui.hotkey("ctrl", "r")

# Wait for manual captcha solving
input("Please solve the CAPTCHA and press Enter when done.")

# Close browser
driver.quit()
