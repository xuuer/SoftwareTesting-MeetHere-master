import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
from conftest import pause

BASE_URL = "http://localhost:8888"


class TestUserManagement:
    def test_login_success(self, driver):
        pause("开始测试：登录成功")
        
        driver.get(f"{BASE_URL}/login")
        pause("进入登录页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
        
        driver.find_element("id", "userID").send_keys("admin")
        pause("输入用户名")
        
        driver.find_element("id", "password").send_keys("admin")
        pause("输入密码")
        
        driver.find_element("id", "submit").click()
        pause("点击登录按钮")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert "登录成功" in alert.text
        alert.accept()
        pause("确认登录成功弹窗")
        
        assert "admin_index" in driver.current_url
        pause("登录成功测试完成")

    def test_login_failure(self, driver):
        pause("开始测试：登录失败")
        
        driver.get(f"{BASE_URL}/login")
        pause("进入登录页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userID")))
        
        driver.find_element("id", "userID").send_keys("wronguser")
        pause("输入错误用户名")
        
        driver.find_element("id", "password").send_keys("wrongpwd")
        pause("输入错误密码")
        
        driver.find_element("id", "submit").click()
        pause("点击登录按钮")
        
        time.sleep(1)
        alert = driver.find_element(By.CSS_SELECTOR, ".alert-danger")
        assert not alert.get_attribute("hidden")
        pause("验证登录失败提示")
        
        pause("登录失败测试完成")

    def test_signup_success(self, driver):
        pause("开始测试：注册成功")
        
        driver.get(f"{BASE_URL}/signup")
        pause("进入注册页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userName")))
        
        driver.find_element("id", "userName").send_keys("测试用户")
        pause("输入昵称")
        
        driver.find_element("id", "email").send_keys("test@example.com")
        pause("输入邮箱")
        
        driver.find_element("id", "phone").send_keys("13800138000")
        pause("输入手机")
        
        driver.find_element("id", "userID").send_keys("testuser_" + str(int(time.time())))
        pause("输入用户名")
        
        driver.find_element("id", "password").send_keys("test1234")
        pause("输入密码")
        
        driver.find_element("id", "submit").click()
        pause("点击注册按钮")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert "注册成功" in alert.text
        alert.accept()
        pause("确认注册成功弹窗")
        
        pause("注册成功测试完成")

    def test_user_info_modify(self, driver):
        pause("开始测试：信息修改")
        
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
        pause("输入账号密码并点击登录")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认登录成功")
        
        time.sleep(2)
        
        driver.get(f"{BASE_URL}/user_info")
        pause("进入个人信息页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userName")))
        
        driver.find_element("id", "userName").clear()
        driver.find_element("id", "userName").send_keys("修改后的昵称")
        pause("修改昵称")
        
        driver.find_element("id", "email").clear()
        driver.find_element("id", "email").send_keys("updated_test@example.com")
        pause("修改邮箱")
        
        driver.find_element("id", "submit").click()
        pause("点击保存按钮")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert "保存成功" in alert.text
        alert.accept()
        pause("确认保存成功")
        
        pause("信息修改测试完成")

    def test_password_reset(self, driver):
        pause("开始测试：密码重置")
        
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
        pause("输入账号密码并点击登录")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert.accept()
        pause("确认登录成功")
        
        time.sleep(2)
        
        driver.get(f"{BASE_URL}/user_info")
        pause("进入个人信息页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "pwdSwitch")))
        
        driver.find_element("id", "pwdSwitch").click()
        pause("点击修改密码开关")
        
        WebDriverWait(driver, 5).until(EC.presence_of_element_located(("id", "passwordOld")))
        
        driver.find_element("id", "passwordOld").send_keys(test_pwd)
        pause("输入原密码")
        
        driver.find_element("id", "passwordNew").send_keys("test1234new")
        pause("输入新密码")
        
        driver.find_element("id", "submit").click()
        pause("点击保存按钮")
        
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert "保存成功" in alert.text
        alert.accept()
        pause("确认保存成功")
        
        pause("密码重置测试完成")

    def test_admin_add_user(self, driver):
        pause("开始测试：管理员新增用户")
        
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
        pause("确认登录成功")
        
        driver.get(f"{BASE_URL}/user_manage")
        pause("进入用户管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        add_button = driver.find_element(By.LINK_TEXT, "添加用户")
        add_button.click()
        pause("点击新增用户按钮")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userName")))
        
        test_user_id = "admin_add_" + str(int(time.time()))
        driver.find_element("id", "userName").send_keys("管理员新增用户")
        pause("输入昵称")
        
        driver.find_element("id", "email").send_keys("admin_add@example.com")
        pause("输入邮箱")
        
        driver.find_element("id", "phone").send_keys("13900139000")
        pause("输入手机")
        
        driver.find_element("id", "userID").send_keys(test_user_id)
        pause("输入用户名")
        
        driver.find_element("id", "password").send_keys("admin1234")
        pause("输入密码")
        
        driver.find_element("id", "submit").click()
        pause("点击提交按钮")
        
        time.sleep(2)
        assert "user_manage" in driver.current_url
        pause("验证跳转成功")
        
        pause("管理员新增用户测试完成")

    def test_admin_edit_user(self, driver):
        pause("开始测试：管理员编辑用户")
        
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
        pause("确认登录成功")
        
        driver.get(f"{BASE_URL}/user_manage")
        pause("进入用户管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(3)
        edit_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-info")
        if len(edit_buttons) > 0:
            pause("找到可编辑用户")
            edit_buttons[9].click()
            pause("点击编辑按钮")
            
            WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "userName")))
            
            driver.find_element("id", "userName").clear()
            driver.find_element("id", "userName").send_keys("修改后的昵称")
            pause("修改昵称")
            
            driver.find_element("id", "email").clear()
            driver.find_element("id", "email").send_keys("updated_admin@example.com")
            pause("修改邮箱")
            
            driver.find_element("id", "submit").click()
            pause("点击提交按钮")
            
            time.sleep(2)
            assert "user_manage" in driver.current_url
            pause("验证跳转成功")
        else:
            pause("暂无用户数据，跳过编辑测试")
        
        pause("管理员编辑用户测试完成")

    def test_admin_delete_user(self, driver):
        pause("开始测试：管理员删除用户")
        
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
        pause("确认登录成功")
        
        driver.get(f"{BASE_URL}/user_manage")
        pause("进入用户管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(3)
        delete_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-danger")
        if len(delete_buttons) > 0:
            pause("找到可删除用户")
            delete_buttons[9].click()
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
            pause("暂无用户数据，跳过删除测试")
        
        pause("管理员删除用户测试完成")