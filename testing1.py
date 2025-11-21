import undetected_chromedriver as uc  
from selenium.webdriver.common.keys import Keys  
from selenium.webdriver.common.action_chains import ActionChains
from selenium_stealth import stealth
import time  
import pydirectinput
import random
import numpy as np
import pyautogui  

# Start Chrome with Stealth Mode


driver = uc.Chrome()  
driver.maximize_window()

# Apply Stealth to Prevent Detection
stealth(driver,
    languages=["en-US", "en"],
    vendor="Google Inc.",
    platform="Win32",
    webgl_vendor="Intel Inc.",
    renderer="Intel Iris OpenGL Engine",
    fix_hairline=True,
)

# Remove `navigator.webdriver`
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

# Open the first site
url = "https://recorder.maricopa.gov/"
driver.get(url)  

time.sleep(5)  

# Open a new tab and switch to it
pydirectinput.keyDown("ctrl")
pydirectinput.press("t")
pydirectinput.keyUp("ctrl")
time.sleep(3)

# Ensure the new tab is open
while len(driver.window_handles) < 2:
    time.sleep(1)

driver.switch_to.window(driver.window_handles[1])  
driver.get(url)  

time.sleep(10)  

# Smooth Human-like Mouse Movement
def human_like_mouse_move(x, y, duration=1.0):
    """Move the mouse in a smooth, human-like path."""
    start_x, start_y = pydirectinput.position()
    num_points = random.randint(10, 20)  
    x_points = np.linspace(start_x, x, num_points)
    y_points = np.linspace(start_y, y, num_points) + np.random.uniform(-3, 3, num_points)

    for i, (x, y) in enumerate(zip(x_points, y_points)):
        speed_factor = (i / num_points) ** 2  # Adds acceleration effect
        pydirectinput.moveTo(int(x), int(y), duration=(duration / num_points) * speed_factor)

# Add a random delay before interacting
time.sleep(random.uniform(10, 15))

# Locate button using PyAutoGUI (replace "Capture.JPG" with actual image)
button_location = pyautogui.locateCenterOnScreen("Capture.JPG", confidence=0.85)

if button_location:
    x, y = button_location  

    # Add slight randomness to avoid exact clicks in the same spot
    x += random.randint(-5, 5)
    y += random.randint(-5, 5)

    # Move to the button smoothly like a human
    human_like_mouse_move(x, y, duration=1)

    # Add a slight pause before clicking
    time.sleep(random.uniform(0.1, 0.5))

    # Simulate human-like click (drag before clicking)
    pydirectinput.moveTo(x-3, y-3)  # Small offset to add randomness
    pydirectinput.moveTo(x, y, duration=random.uniform(0.2, 0.8))  
    pydirectinput.mouseDown()
    time.sleep(random.uniform(0.1, 0.3))  # Hold click for a random time
    pydirectinput.mouseUp()

    print("Button clicked more humanly!")

time.sleep(8)

# Close the new tab
driver.close()  

# Switch back to the original tab
driver.switch_to.window(driver.window_handles[0])  
print("New tab closed, switched back to original tab.")

# Refresh the page using PyDirectInput
time.sleep(5)
pydirectinput.keyDown("ctrl")
pydirectinput.press("r")
pydirectinput.keyUp("ctrl")

# Wait for manual captcha solving
input("Please solve the CAPTCHA and press Enter when done.")

# Close browser
driver.quit()
