# date : 2508201140
# model: FASTTEXT_300_SMALL
# search width: 5
# beam width: 5
# text weight: 3
# model load time: 47.416624546051025
# generation time: 36.72422003746033
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
from time import sleep

def testNodeIdNotFoundPage(driver):
    driver.get('http://localhost:8980/opennms/event/detail.jsp?id=999999999')
    driver.implicitly_wait(10)
    driver.save_screenshot('test_script/opennms_exp/screenshots/open_20250820_114001_1088.png')
    driver.find_element(By.ID,'input_j_username').screenshot('test_script/opennms_exp/screenshots/enter_20250820_114001_1726.png')
    driver.find_element(By.ID,'input_j_username').clear()
    driver.find_element(By.ID,'input_j_username').send_keys('admin')
    driver.find_element(By.ID,'input_j_password').screenshot('test_script/opennms_exp/screenshots/enter_20250820_114001_7251.png')
    driver.find_element(By.ID,'input_j_password').clear()
    driver.find_element(By.ID,'input_j_password').send_keys('admin')
    driver.find_element(By.NAME,'Login').screenshot('test_script/opennms_exp/screenshots/click_20250820_114001_3340.png')
    driver.find_element(By.NAME,'Login').click()
    assert driver.find_element(By.XPATH,'/html/body/div/p').is_displayed()
    driver.find_element(By.XPATH,'/html/body/div/p').screenshot('test_script/opennms_exp/screenshots/assert_element_20250820_114001_6420.png')

