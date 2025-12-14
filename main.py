import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import os

def startBot(username, password, url):
    path = "Enter path"

    service = Service(path)

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=chrome_options)

    print("Opening the login page...")
    driver.get(url)

    print("Filling in the username...")
    driver.find_element(By.ID, "login_field").send_keys(username)

    print("Filling in the password...")
    driver.find_element(By.ID, "password").send_keys(password)

    print("Clicking the login button...")
    driver.find_element(By.NAME, "commit").click()

    print("Login process initiated...")
    time.sleep(5)

    driver.quit()


#driver code
#Enter below your login credentials
username = "enter a username"
password = "enter a password"

 #URL of the login page of site
 # whuich you want to automate login.
url = "Enter URL"

 #Call the function
startBot(username, password, url)
