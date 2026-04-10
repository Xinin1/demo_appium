import pytest
import allure
from common.logger import get_logger
from pages.login_page import Login_Page

@allure.epic("登录模块")
@allure.feature("登录")
class TestLogin:
    @allure.story("正常登录流程")
    @allure.title("登录成功：正确手机号、验证码")
    def test_login(self):
        login_page = Login_Page(self.driver)

        with allure.step("点击手机号图标"):
            login_page.click_phone()
            login_page.click_region()
            login_page.send_input_title(66)
            login_page.click_thailand()
            login_page.click_et_phone(22422420201)
            login_page.click_login_bt()
            login_page.click_et(1212)

