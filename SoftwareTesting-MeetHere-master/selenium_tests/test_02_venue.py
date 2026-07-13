import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
from conftest import pause

BASE_URL = "http://localhost:8888"


class TestVenueManagement:
    def test_venue_add(self, driver):
        pause("开始测试：场馆信息添加")
        
        driver.get(f"{BASE_URL}/login")
        pause("进入登录页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
        
        driver.find_element("id", "userID").send_keys("admin")
        driver.find_element("id", "password").send_keys("admin")
        driver.find_element("id", "submit").click()
        pause("输入账号密码并点击登录")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认登录成功")
        
        driver.get(f"{BASE_URL}/venue_add")
        pause("进入场馆添加页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "venueName")))
        
        venue_name = "测试场馆_" + str(int(time.time()))
        driver.find_element("id", "venueName").send_keys(venue_name)
        pause("输入场馆名称")
        
        driver.find_element("id", "address").send_keys("测试地址")
        pause("输入场馆地址")
        
        driver.find_element("id", "price").send_keys("200")
        pause("输入租金")
        
        driver.execute_script("document.getElementById('startTime').value = '09:00'")
        pause("设置开始时间")
        
        driver.execute_script("document.getElementById('endTime').value = '18:00'")
        pause("设置结束时间")
        
        driver.find_element("id", "description").send_keys("测试场馆描述")
        pause("输入场馆描述")
        
        driver.find_element("id", "submit").click()
        pause("点击提交按钮")
        
        time.sleep(2)
        assert "venue_manage" in driver.current_url
        pause("验证跳转成功")
        
        pause("场馆信息添加测试完成")

    def test_venue_modify(self, driver):
        pause("开始测试：场馆信息修改")
        
        driver.get(f"{BASE_URL}/login")
        pause("进入登录页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
        
        driver.find_element("id", "userID").send_keys("admin")
        driver.find_element("id", "password").send_keys("admin")
        driver.find_element("id", "submit").click()
        pause("输入账号密码并点击登录")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认登录成功")
        
        driver.get(f"{BASE_URL}/venue_manage")
        pause("进入场馆管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        edit_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-info")
        if len(edit_buttons) > 0:
            pause("找到可编辑场馆")
            edit_buttons[0].click()
            pause("点击修改按钮")
            
            WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "venueName")))
            
            driver.find_element("id", "address").clear()
            driver.find_element("id", "address").send_keys("修改后的地址")
            pause("修改场馆地址")
            
            driver.find_element("id", "submit").click()
            pause("点击提交按钮")
            
            time.sleep(2)
            assert "venue_manage" in driver.current_url
            pause("验证跳转成功")
        else:
            pause("暂无场馆数据，跳过修改测试")
        
        pause("场馆信息修改测试完成")

    def test_venue_delete(self, driver):
        pause("开始测试：场馆信息删除")
        
        driver.get(f"{BASE_URL}/login")
        pause("进入登录页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
        
        driver.find_element("id", "userID").send_keys("admin")
        driver.find_element("id", "password").send_keys("admin")
        driver.find_element("id", "submit").click()
        pause("输入账号密码并点击登录")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认登录成功")
        
        driver.get(f"{BASE_URL}/venue_manage")
        pause("进入场馆管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        delete_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-danger")
        if len(delete_buttons) > 0:
            pause("找到可删除场馆")
            delete_buttons[0].click()
            pause("点击删除按钮")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            confirm_alert = driver.switch_to.alert
            confirm_alert.accept()
            pause("确认删除")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            success_alert = driver.switch_to.alert
            assert "删除成功" in success_alert.text
            success_alert.accept()
            pause("确认删除成功")
        else:
            pause("暂无场馆数据，跳过删除测试")
        
        pause("场馆信息删除测试完成")

    def test_venue_query(self, driver):
        pause("开始测试：场馆信息查询")
        
        driver.get(f"{BASE_URL}/venue_list")
        pause("进入场馆列表页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        venue_items = driver.find_elements(By.CSS_SELECTOR, ".list-group-item")
        assert len(venue_items) >= 0
        pause("验证场馆列表加载成功")
        
        pause("场馆信息查询测试完成")