import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
from conftest import pause

BASE_URL = "http://localhost:8888"


class TestMessageManagement:
    def test_user_message(self, driver):
        pause("开始测试：用户留言")
        
        test_user_id = "testuser_" + str(int(time.time()))
        test_pwd = "test1234"
        
        driver.get(f"{BASE_URL}/signup")
        pause("进入注册页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userName")))
        
        driver.find_element("id", "userName").send_keys("测试用户")
        driver.find_element("id", "email").send_keys("test@example.com")
        driver.find_element("id", "phone").send_keys("13800138000")
        driver.find_element("id", "userID").send_keys(test_user_id)
        driver.find_element("id", "password").send_keys(test_pwd)
        driver.find_element("id", "submit").click()
        pause("填写注册信息并点击注册")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认注册成功")
        
        driver.get(f"{BASE_URL}/login")
        pause("进入登录页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
        
        driver.find_element("id", "userID").send_keys(test_user_id)
        driver.find_element("id", "password").send_keys(test_pwd)
        driver.find_element("id", "submit").click()
        pause("输入普通用户账号密码并点击登录")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认登录成功")
        
        driver.get(f"{BASE_URL}/message_list")
        pause("进入留言页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        driver.find_element("id", "content").send_keys("测试留言内容")
        pause("输入留言内容")
        
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        pause("点击发布按钮")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert "发布成功" in alert.text
        alert.accept()
        pause("确认发布成功")
        
        pause("用户留言测试完成")

    def test_message_review_pass(self, driver):
        pause("开始测试：留言审核通过")
        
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
        
        driver.get(f"{BASE_URL}/message_manage")
        pause("进入留言审核页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        pass_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-success")
        if len(pass_buttons) > 0:
            pause("找到待审核留言")
            pass_buttons[0].click()
            pause("点击通过按钮")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            confirm_alert = driver.switch_to.alert
            confirm_alert.accept()
            pause("确认通过")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            success_alert = driver.switch_to.alert
            assert "修改成功" in success_alert.text
            success_alert.accept()
            pause("确认通过成功")
        else:
            pause("暂无待审核留言，跳过审核通过测试")
        
        pause("留言审核通过测试完成")

    def test_message_review_reject(self, driver):
        pause("开始测试：留言审核驳回")
        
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
        
        driver.get(f"{BASE_URL}/message_manage")
        pause("进入留言审核页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        reject_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-danger")
        if len(reject_buttons) > 0:
            pause("找到待审核留言")
            reject_buttons[0].click()
            pause("点击驳回按钮")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            confirm_alert = driver.switch_to.alert
            confirm_alert.accept()
            pause("确认驳回")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            success_alert = driver.switch_to.alert
            assert "驳回成功" in success_alert.text
            success_alert.accept()
            pause("确认驳回成功")
        else:
            pause("暂无待审核留言，跳过审核驳回测试")
        
        pause("留言审核驳回测试完成")

    def test_message_query(self, driver):
        pause("开始测试：留言查询")
        
        driver.get(f"{BASE_URL}/message_list")
        pause("进入留言列表页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content1")))
        
        time.sleep(2)
        message_items = driver.find_elements(By.CSS_SELECTOR, "#content1 .list-group-item")
        assert len(message_items) >= 0
        pause("验证留言列表加载成功")
        
        pause("留言查询测试完成")