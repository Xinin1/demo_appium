#封装显示等待和异常处理，防止因元素加载慢导致的脚本不稳定
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.logger import get_logger


logger = get_logger("页面元素增加显示等待和异常处理")

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        #设置全局等待10s
        self.wait = WebDriverWait(driver, 10)

    def find_elements(self, locator):
        '''封装元素查找，增加显示等待'''
        try:
            logger.info(f'查找元素：{locator}')
            #暂停10s等待找到元素，超过10s没找到则报错
            return self.wait.until(EC.presence_of_element_located(locator))
        except Exception as e:
            logger.error(f'元素未找到：{locator},报错：{e}')
            raise

    def click(self, locator):
        '''封装点击操作'''
        element = self.find_elements(locator)
        element.click()
        logger.info(f'点击元素：{locator}')

    def send_keys(self, locator, text):
        '''封装输入操作'''
        element = self.find_elements(locator)
        element.clear()
        element.send_keys(text)
        logger.info(f'输入内容：{locator}')
