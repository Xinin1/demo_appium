from pywinauto.findwindows import find_elements
from common.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy

class Login_Page(BasePage):
    #定义元素定位器（Locator）
    #登录页面元素
    phone = (AppiumBy.ID, 'com.lufei.app:id/login_type_phone')
    snapchat = (AppiumBy.ID, 'com.lufei.app:id/login_type_snapchat')
    tiktok = (AppiumBy.ID, 'com.lufei.app:id/login_type_tiktok')

    #输入手机号页面元素
    region = (AppiumBy.ID, 'com.lufei.app:id/tvRegion')
    et_phone = (AppiumBy.ID, 'com.lufei.app:id/et_phone')
    login_bt = (AppiumBy.ID, 'com.lufei.app:id/iv_login_next')

    #区号页面元素
    input_title = (AppiumBy.ID, 'com.lufei.app:id/etSearch')
    thailand = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Thailand")')

    #验证码页面元素
    et_1 = (AppiumBy.ID,'com.lufei.app:id/et_1')

    et_2 = (AppiumBy.ID, 'com.lufei.app:id/et_2')
    et_3 = (AppiumBy.ID, 'com.lufei.app:id/et_3')
    et_4 = (AppiumBy.ID, 'com.lufei.app:id/et_4')


    def click_phone(self):
        self.click(self.phone)

    def click_snapchat(self):
        self.click(self.snapchat)

    def click_tiktok(self):
        self.click(self.tiktok)

    def click_region(self):
        self.click(self.region)

    def send_input_title(self, code):
        self.click(self.input_title)
        self.send_keys(self.input_title, code)

    def click_thailand(self):
        self.click(self.thailand)

    def click_et_phone(self,phone):
        self.click(self.et_phone)
        self.send_keys(self.et_phone, phone)


    def click_login_bt(self):
        self.click(self.login_bt)

    def click_et(self,member1):
        self.click(self.et_1)
        self.send_keys(self.et_1, member1)
        # self.click(self.et_2)
        # self.send_keys(self.et_2, member2)
        # self.click(self.et_3)
        # self.send_keys(self.et_3, member3)
        # self.click(self.et_4)
        # self.send_keys(self.et_4, member4)







