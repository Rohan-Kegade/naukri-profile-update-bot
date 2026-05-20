from DriverSetup import DriverSetup
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from dotenv import load_dotenv
import time
import os
import random

# ---------------- HUMAN LIKE FUNCTIONS ---------------- #

def human_type(element, text, min_delay=0.05, max_delay=0.2):
    """Type text letter by letter with random delay"""
    for char in text:
        element.send_keys(char)
        time.sleep(random.uniform(min_delay, max_delay))

def human_clear(element):
    """Clear field like human"""
    element.click()
    time.sleep(random.uniform(0.3, 0.8))
    element.send_keys(Keys.CONTROL + "a")
    time.sleep(random.uniform(0.2, 0.5))
    element.send_keys(Keys.DELETE)
    time.sleep(random.uniform(0.3, 0.7))

def human_click(driver, element):
    driver.execute_script("""
        arguments[0].scrollIntoView({
            behavior: 'smooth',
            block: 'center'
        });
    """, element)

    time.sleep(random.uniform(0.8, 1.5))

    try:
        element.click()
    except:
        driver.execute_script("arguments[0].click();", element)

    time.sleep(random.uniform(0.5, 1.2))

# ---------------- START SCRIPT ---------------- #

start_time = time.time()
load_dotenv()

driverSetup = DriverSetup()
driver = driverSetup.getDriver()
wait = WebDriverWait(driver, 20)

URL = os.getenv("URL")
driver.get(URL)

wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
time.sleep(random.uniform(2, 4))

# ---------------- LOGIN (Human Style) ---------------- #

username_input = wait.until(EC.element_to_be_clickable((By.ID, "usernameField")))
human_type(username_input, os.getenv("USER_NAME"))

time.sleep(random.uniform(0.5, 1.5))

password_input = wait.until(EC.element_to_be_clickable((By.ID, "passwordField")))
human_type(password_input, os.getenv("PASSWORD"))

time.sleep(random.uniform(1, 2))

login_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[text()='Login']"))
)

human_click(driver, login_button)

# Wait until logged in
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "View profile")))

time.sleep(random.uniform(1, 3))

view_profile = wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "View profile"))
)
human_click(driver, view_profile)

# ---------------- LOOP 10 TIMES ---------------- #

for i in range(10):

    print(f"Iteration {i+1} started")

    time.sleep(random.uniform(1, 3))

    edit_icon = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//em[contains(@class,'edit') and text()='editOneTheme']"))
    )
    human_click(driver, edit_icon)

    name_input = wait.until(
        EC.element_to_be_clickable((By.ID, "name"))
    )

    human_clear(name_input)
    human_type(name_input, os.getenv("PROFILE_NAME"))

    time.sleep(random.uniform(1, 3))

    save_button = wait.until(
        EC.element_to_be_clickable((By.ID, "saveBasicDetailsBtn"))
    )

    human_click(driver, save_button)
    time.sleep(5)

    print(f"Iteration {i+1} completed")

    # Wait ~15 minutes (randomized to look natural)
    # if i < 9:
    #     # wait_time = 10 
    #     wait_time = random.randint(180, 200)  # around 15 mins
    #     print(f"Waiting {wait_time} seconds (~15 mins)")
    #     time.sleep(wait_time)

    driver.refresh()
    time.sleep(60*3)

    # wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

time.sleep(random.uniform(1, 3))

drawer_icon = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "img.nI-gNb-icon-img"))
)

drawer_icon.click()

time.sleep(random.uniform(1, 3))

logout_btn = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-type='logoutLink']"))
)

human_click(driver, logout_btn)

time.sleep(random.uniform(1, 3))

print("All iterations completed.")
driver.quit()

quit()