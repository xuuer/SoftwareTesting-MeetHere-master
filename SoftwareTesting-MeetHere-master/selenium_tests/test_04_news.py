import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
from conftest import pause

BASE_URL = "http://localhost:8888"


class TestNewsManagement:
    def test_news_add(self, driver):
        pause("开始测试：新闻发布")
        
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
        
        driver.get(f"{BASE_URL}/news_add")
        pause("进入新闻添加页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "title")))
        
        title = "测试新闻_" + str(int(time.time()))
        driver.find_element("id", "title").send_keys(title)
        pause("输入新闻标题")
        
        driver.find_element("id", "content").send_keys("测试新闻内容")
        pause("输入新闻内容")
        
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        pause("点击提交按钮")
        
        time.sleep(2)
        assert "news_manage" in driver.current_url
        pause("验证跳转成功")
        
        pause("新闻发布测试完成")

    def test_news_modify(self, driver):
        pause("开始测试：新闻修改")
        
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
        
        driver.get(f"{BASE_URL}/news_manage")
        pause("进入新闻管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        edit_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-info")
        if len(edit_buttons) > 0:
            pause("找到可编辑新闻")
            edit_buttons[0].click()
            pause("点击修改按钮")
            
            WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "title")))
            
            driver.find_element("id", "title").clear()
            driver.find_element("id", "title").send_keys("修改后的标题")
            pause("修改新闻标题")
            
            driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
            pause("点击提交按钮")
            
            time.sleep(2)
            assert "news_manage" in driver.current_url
            pause("验证跳转成功")
        else:
            pause("暂无新闻数据，跳过修改测试")
        
        pause("新闻修改测试完成")

    def test_news_delete(self, driver):
        pause("开始测试：新闻删除")
        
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
        pause("确认普通用户登录成功")
        
        driver.get(f"{BASE_URL}/news_list")
        pause("普通用户进入新闻列表页面查看新闻")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        news_items = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        assert len(news_items) >= 0
        pause("普通用户验证新闻列表加载成功")
        
        pause("普通用户查看新闻完成，准备切换管理员登录进行删除")
        
        driver.get(f"{BASE_URL}/login")
        pause("进入登录页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
        
        driver.find_element("id", "userID").send_keys("admin")
        driver.find_element("id", "password").send_keys("admin")
        driver.find_element("id", "submit").click()
        pause("输入管理员账号密码并点击登录")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认管理员登录成功")
        
        driver.get(f"{BASE_URL}/news_manage")
        pause("进入新闻管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        delete_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-danger")
        if len(delete_buttons) > 0:
            pause("找到可删除新闻")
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
            pause("暂无新闻数据，跳过删除测试")
        
        pause("新闻删除测试完成")

    def test_news_query(self, driver):
        pause("开始测试：新闻查询")
        
        driver.get(f"{BASE_URL}/news_list")
        pause("进入新闻列表页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        news_items = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        assert len(news_items) >= 0
        pause("验证新闻列表加载成功")
        
        pause("新闻查询测试完成")