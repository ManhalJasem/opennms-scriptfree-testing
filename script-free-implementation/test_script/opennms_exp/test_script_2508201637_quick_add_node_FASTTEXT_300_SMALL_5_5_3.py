# date : 2508201637
# model: FASTTEXT_300_SMALL
# search width: 5
# beam width: 5
# text weight: 3
# model load time: 40.51848077774048
# generation time: 37.01866102218628
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
from time import sleep

def testQuickAddNode(driver):
    driver.get('http://localhost:8980/opennms')
    driver.implicitly_wait(10)
    driver.save_screenshot('test_script/opennms_exp/screenshots/open_20250820_163751_1063.png')
    driver.find_element(By.ID,'input_j_username').screenshot('test_script/opennms_exp/screenshots/enter_20250820_163751_6688.png')
    driver.find_element(By.ID,'input_j_username').clear()
    driver.find_element(By.ID,'input_j_username').send_keys('admin')
    driver.find_element(By.ID,'input_j_password').screenshot('test_script/opennms_exp/screenshots/enter_20250820_163751_4408.png')
    driver.find_element(By.ID,'input_j_password').clear()
    driver.find_element(By.ID,'input_j_password').send_keys('admin')
    driver.find_element(By.NAME,'Login').screenshot('test_script/opennms_exp/screenshots/click_20250820_163751_9536.png')
    driver.find_element(By.NAME,'Login').click()
    driver.find_element(By.NAME,'nav-admin-quick-add').screenshot('test_script/opennms_exp/screenshots/click_20250820_163751_5645.png')
    driver.find_element(By.NAME,'nav-admin-quick-add').click()

