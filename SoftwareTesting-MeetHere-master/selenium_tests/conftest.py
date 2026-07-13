import pytest
import sys
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "http://localhost:8888"
ADMIN_USER = "admin"
ADMIN_PWD = "admin"


def pause(message="按回车键继续..."):
    print(message)
    print("(回车继续)")
    try:
        sys.stdin.flush()
        sys.stdin.readline()
    except Exception:
        pass


@pytest.fixture(scope="session")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def admin_login(driver):
    driver.get(f"{BASE_URL}/login")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
    
    driver.find_element("id", "userID").send_keys(ADMIN_USER)
    driver.find_element("id", "password").send_keys(ADMIN_PWD)
    driver.find_element("id", "submit").click()
    
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert "登录成功" in alert.text
    alert.accept()
    
    yield driver
    
    driver.get(f"{BASE_URL}/quit.do")


@pytest.fixture(scope="function")
def user_login(driver):
    driver.get(f"{BASE_URL}/login")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
    
    driver.find_element("id", "userID").send_keys("testuser")
    driver.find_element("id", "password").send_keys("test1234")
    driver.find_element("id", "submit").click()
    
    try:
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        if "登录成功" in alert.text:
            alert.accept()
            yield driver
        else:
            alert.accept()
            raise Exception("用户登录失败")
    except Exception:
        raise Exception("用户登录失败")
    
    driver.get(f"{BASE_URL}/quit.do")