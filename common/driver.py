
from common.devices import get_devices
from common.logger import get_logger
from appium import webdriver
from appium.options.android import UiAutomator2Options

logger = get_logger("初始化驱动")
class Driver:
    def __init__(self):
        logger.info(f"{'-'*10}正在获取配置中{'-'*10}")
        # self.driver = None
        caps,url = get_devices()
        self.device = caps
        self.appium_url = url
        logger.info(f'获取配置{self.device},url:{self.appium_url}')


    def get_driver(self):
        try:
            options = UiAutomator2Options()
            options.load_capabilities(self.device)
            driver = webdriver.Remote(self.appium_url, options=options)
            logger.info(f'驱动初始化成功：{self.device['appPackage']}')
            return driver
        except Exception as e:
            logger.info(f'驱动初始化失败：{str(e)}')
            raise

    def quit_driver(self, driver):
        if driver:
            driver.quit()
            logger.info('驱动已销毁')






