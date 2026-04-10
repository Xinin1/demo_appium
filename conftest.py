import pytest
import allure
from common.driver import Driver
from common.logger import get_logger

#初始化驱动管理器
dm = Driver()

@pytest.fixture(scope="function",autouse=True)
def driver_setup(request):
    '''
    scope='function':每个测试函数执行前都会运行
    autouse=True：自动应用，无需在测试用例中手动调用
    '''
    #1、setup：启动APP
    driver = dm.get_driver()
    request.cls.driver = driver #将driver绑定到测试类的实例上
    yield driver

