from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://ums.lpu.in/lpuums/loginNew.aspx")
time.sleep(5)

username = driver.find_element(By.ID, "txtU")
username.send_keys("")  

password = driver.find_element(By.ID, "TxtpwdAutoId_8767")
password.send_keys("password")  

login_button = driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
login_button.click()

time.sleep(10)

driver.quit()