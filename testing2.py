import undetected_chromedriver as uc  
from selenium.webdriver.common.keys import Keys  
from selenium.webdriver.chrome.options import Options
import time  
import pyautogui
import random
import numpy as np
from selenium import webdriver
from fake_useragent import UserAgent  

ua = UserAgent()
 
# Start Chrome
options = uc.ChromeOptions()
options.add_argument(f"user-agent={ua}") 
# options.add_argument("--disable-blink-features=AutomationControlled")  
options.add_argument("--user-data-dir=C:\\Users\\ANIQ\\AppData\\Local\\Google\\Chrome\\User Data")  
options.add_argument("--profile-directory=Default")  

driver = uc.Chrome(options=options, version_main=131)
driver.get("https://recorder.maricopa.gov/")  
url = "https://recorder.maricopa.gov/"
driver.get(url)  

time.sleep(3)  # Keep it open for a few
 
pyautogui.hotkey("ctrl", "t")    
time.sleep(2)  # Give some time for the new tab to open

# Ensure the new tab exists before switching
while len(driver.window_handles) < 2:
    time.sleep(1)  # Wait until the second tab opens

# Switch to the new tab
driver.switch_to.window(driver.window_handles[1])  
driver.get(url)  # Open the same site in the new tab

time.sleep(20)  # Keep it open for a few seconds

# Locate button using PyAutoGUI
screenshot = pyautogui.screenshot()
screenshot.save("screenshot.png")
def human_like_mouse_move(x, y, duration=1.0):
    """Move the mouse in a smooth, curved path instead of a straight line."""
    start_x, start_y = pyautogui.position()
    num_points = random.randint(10, 20)  # Number of intermediate points
    x_points = np.linspace(start_x, x, num_points)
    y_points = np.linspace(start_y, y, num_points) + np.random.uniform(-3, 3, num_points)

    for x, y in zip(x_points, y_points):
        pyautogui.moveTo(x, y, duration=duration / num_points)

# Add a random delay before starting (to prevent detection)
time.sleep(random.uniform(12, 17))

button_location = pyautogui.locateCenterOnScreen("Capture.JPG", confidence=0.9)

if button_location:
    x, y = button_location  

    # Add slight randomness to avoid exact clicks in the same spot
    x += random.randint(-5, 5)
    y += random.randint(-5, 5)

    # Move to the button smoothly like a human
    human_like_mouse_move(x, y, duration=1)

    # Add a slight pause before clicking
    time.sleep(0.7)

    # Simulate human-like click (holding the button for a short time)
    pyautogui.mouseDown()
    time.sleep(0.1)  # Hold click
    pyautogui.mouseUp()

    print("Button clicked more humanly!")
# button_location = pyautogui.locateCenterOnScreen("Capture.JPG", confidence=0.9)
# print(button_location)  
# if button_location:
#     x, y = button_location
#     x += random.randint(-3, 3)  # Slight randomness in click position
#     y += random.randint(-3, 3)
    
#     pyautogui.moveTo(x, y, duration=random.uniform(0.5, 1.5))  # Smooth move
#     time.sleep(random.uniform(0.2, 0.5))  # Delay before click
#     pyautogui.mouseDown()
#     time.sleep(random.uniform(0.1, 0.3))  # Holding the click
#     pyautogui.mouseUp()
    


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
