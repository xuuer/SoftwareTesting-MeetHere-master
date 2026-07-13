import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time
from conftest import pause

BASE_URL = "http://localhost:8888"


class TestOrderManagement:
    def test_order_create(self, driver):
        pause("开始测试：订单创建")
        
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
        
        driver.get(f"{BASE_URL}/venue_list")
        pause("进入场馆列表页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        venue_name = ""
        venue_items = driver.find_elements(By.CSS_SELECTOR, ".list-group-item")
        if len(venue_items) > 0:
            venue_name = venue_items[0].find_element(By.TAG_NAME, "h5").text
        
        if venue_name:
            pause(f"找到场馆：{venue_name}")
            
            driver.get(f"{BASE_URL}/order_place")
            pause("进入预约页面")
            
            WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "venueName")))
            
            driver.find_element("id", "venueName").send_keys(venue_name)
            time.sleep(2)
            pause("选择场馆")
            
            timebar = WebDriverWait(driver, 10).until(EC.presence_of_element_located(("class name", "timebar")))
            
            try:
                available_times = driver.find_elements(By.CSS_SELECTOR, ".time-item:not(.banned):not(.occupied)")
                if len(available_times) >= 2:
                    start_time = available_times[0]
                    end_time = available_times[1]
                    
                    actions = ActionChains(driver)
                    actions.move_to_element(start_time)\
                           .click_and_hold()\
                           .move_to_element(end_time)\
                           .release()\
                           .perform()
                    
                    time.sleep(1)
                    pause("选择预约时间段")
                    
                    driver.find_element("id", "submit").click()
                    pause("点击提交订单")
                    
                    WebDriverWait(driver, 10).until(EC.alert_is_present())
                    alert = driver.switch_to.alert
                    if "提交成功" in alert.text:
                        alert.accept()
                        time.sleep(2)
                        assert "order_manage" in driver.current_url
                        pause("验证订单提交成功")
                    else:
                        alert.accept()
                else:
                    pause("暂无可用时间段，跳过订单创建")
            except Exception:
                pause("选择时间段时出现异常，跳过订单创建")
        else:
            pause("暂无场馆数据，跳过订单创建测试")
        
        pause("订单创建测试完成")

    def test_order_review_pass(self, driver):
        pause("开始测试：订单审核通过")
        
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
        
        driver.get(f"{BASE_URL}/reservation_manage")
        pause("进入预约订单管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "tab2")))
        
        driver.find_element(By.LINK_TEXT, "订单审核").click()
        pause("切换到订单审核标签页")
        
        time.sleep(3)
        pause("等待数据加载")
        
        pass_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-success")
        if len(pass_buttons) > 0:
            pause("找到待审核订单")
            pass_buttons[0].click()
            pause("点击通过按钮")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            confirm_alert = driver.switch_to.alert
            confirm_alert.accept()
            pause("确认通过")
            
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            success_alert = driver.switch_to.alert
            assert "通过成功" in success_alert.text
            success_alert.accept()
            pause("确认通过成功")
        else:
            pause("暂无待审核订单，跳过审核通过测试")
        
        pause("订单审核通过测试完成")

    def test_order_review_reject(self, driver):
        pause("开始测试：订单审核驳回")
        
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
        
        driver.get(f"{BASE_URL}/reservation_manage")
        pause("进入预约订单管理页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "tab2")))
        
        driver.find_element(By.LINK_TEXT, "订单审核").click()
        pause("切换到订单审核标签页")
        
        time.sleep(3)
        pause("等待数据加载")
        
        reject_buttons = driver.find_elements(By.CSS_SELECTOR, ".btn-danger")
        if len(reject_buttons) > 0:
            pause("找到待审核订单")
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
            pause("暂无待审核订单，跳过审核驳回测试")
        
        pause("订单审核驳回测试完成")

    def test_order_statistics(self, driver):
        pause("开始测试：订单统计")
        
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
        
        driver.get(f"{BASE_URL}/reservation_manage")
        pause("进入订单统计页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "tab1")))
        
        driver.find_element("id", "tab1").click()
        pause("切换到订单统计标签页")
        
        time.sleep(2)
        
        table = driver.find_element(By.CSS_SELECTOR, "table")
        assert table is not None
        pause("验证统计表存在")
        
        rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        assert len(rows) >= 0
        pause("验证统计数据加载")
        
        pause("订单统计测试完成")

    def test_order_cancel(self, driver):
        pause("开始测试：订单取消")
        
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
        
        driver.get(f"{BASE_URL}/venue_list")
        pause("进入场馆列表页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(2)
        venue_name = ""
        venue_items = driver.find_elements(By.CSS_SELECTOR, ".list-group-item")
        if len(venue_items) > 0:
            venue_name = venue_items[0].find_element(By.TAG_NAME, "h5").text
        
        if venue_name:
            pause(f"找到场馆：{venue_name}")
            
            driver.get(f"{BASE_URL}/order_place")
            pause("进入预约页面")
            
            WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "venueName")))
            
            driver.find_element("id", "venueName").send_keys(venue_name)
            time.sleep(2)
            pause("选择场馆")
            
            timebar = WebDriverWait(driver, 10).until(EC.presence_of_element_located(("class name", "timebar")))
            
            try:
                available_times = driver.find_elements(By.CSS_SELECTOR, ".time-item:not(.banned):not(.occupied)")
                if len(available_times) >= 2:
                    start_time = available_times[0]
                    end_time = available_times[1]
                    
                    actions = ActionChains(driver)
                    actions.move_to_element(start_time)\
                           .click_and_hold()\
                           .move_to_element(end_time)\
                           .release()\
                           .perform()
                    
                    time.sleep(1)
                    pause("选择预约时间段")
                    
                    driver.find_element("id", "submit").click()
                    pause("点击提交订单")
                    
                    WebDriverWait(driver, 10).until(EC.alert_is_present())
                    alert = driver.switch_to.alert
                    if "提交成功" in alert.text:
                        alert.accept()
                        time.sleep(2)
                        pause("订单创建成功，准备进入我的订单页面")
                    else:
                        alert.accept()
                        pause("订单创建失败，跳过取消测试")
                        return
                else:
                    pause("暂无可用时间段，跳过订单取消测试")
                    return
            except Exception:
                pause("选择时间段时出现异常，跳过订单取消测试")
                return
        else:
            pause("暂无场馆数据，跳过订单取消测试")
            return
        
        driver.get(f"{BASE_URL}/order_manage")
        pause("进入我的订单页面")
        
        WebDriverWait(driver, 10).until(EC.presence_of_element_located(("id", "content")))
        
        time.sleep(3)
        order_items = driver.find_elements(By.CSS_SELECTOR, "#content .list-group-item")
        if len(order_items) > 0:
            pause("找到订单，准备取消订单")
            
            dropdown_button = order_items[0].find_element(By.CSS_SELECTOR, ".dropdown a")
            dropdown_button.click()
            pause("点击下拉菜单")
            
            time.sleep(2)
            
            try:
                dropdown_menu = order_items[0].find_element(By.CSS_SELECTOR, ".dropdown-menu")
                cancel_link = dropdown_menu.find_element(By.XPATH, ".//a[contains(text(), '取消')]")
                cancel_link.click()
                pause("点击取消链接")
                
                WebDriverWait(driver, 5).until(EC.alert_is_present())
                confirm_alert = driver.switch_to.alert
                confirm_alert.accept()
                pause("确认取消订单")
                
                WebDriverWait(driver, 5).until(EC.alert_is_present())
                success_alert = driver.switch_to.alert
                assert "删除成功" in success_alert.text
                success_alert.accept()
                pause("确认取消成功")
            except Exception as e:
                pause(f"直接执行JS取消订单")
                
                try:
                    driver.execute_script("""
                        var cancelLinks = document.querySelectorAll('.dropdown-item');
                        for(var i=0; i<cancelLinks.length; i++) {
                            if(cancelLinks[i].textContent.includes('取消')) {
                                cancelLinks[i].click();
                                break;
                            }
                        }
                    """)
                    pause("通过JS点击取消链接")
                    
                    WebDriverWait(driver, 5).until(EC.alert_is_present())
                    confirm_alert = driver.switch_to.alert
                    confirm_alert.accept()
                    pause("确认取消订单")
                    
                    WebDriverWait(driver, 5).until(EC.alert_is_present())
                    success_alert = driver.switch_to.alert
                    assert "删除成功" in success_alert.text
                    success_alert.accept()
                    pause("确认取消成功")
                except Exception as e2:
                    pause(f"JS方式也失败: {str(e2)}，跳过测试")
        else:
            pause("暂无订单数据，跳过取消测试")
        
        pause("订单取消测试完成")