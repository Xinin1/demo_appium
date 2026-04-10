import logging
import sys
from appium import webdriver
from appium.options.android import UiAutomator2Options


# 1. 强制开启最详细的日志，直接打印到屏幕
logging.basicConfig(level=logging.DEBUG, stream=sys.stdout, format='%(levelname)s: %(message)s')
logger = logging.getLogger("DebugTest")


def get_simple_caps():
    # 这里直接硬编码配置，绕过你的 common.devices 模块
    # 请确保这里的 appPackage 是你手机上确实存在的
    return {
        "platformName": "Android",
        "platformVersion": "12",
        "deviceName": "783f16b6",
        "appPackage": "com.lufei.app",
        "appActivity": "com.pico.live.app.entrance.MainActivity",
        "noReset": True,
        "unicodeKeyboard": True,
        "resetKeyboard": True,
        "automationName": "UiAutomator2",
    }


def main():
    logger.info("=== 脚本开始执行 ===")

    try:
        logger.info("1. 正在准备配置信息...")
        caps = get_simple_caps()
        url = "http://127.0.0.1:4723"

        logger.info(f"2. 配置准备完毕，目标包名: {caps['appPackage']}")

        logger.info("3. 正在构建 UiAutomator2Options...")
        options = UiAutomator2Options()
        options.load_capabilities(caps)

        logger.info("4. 正在向 Appium Server 发送请求 (这一步会阻塞)...")
        # 注意：如果这里没有任何日志输出，说明代码卡在这一行之前，或者被系统底层拦截了
        driver = webdriver.Remote(url, options=options)

        logger.info("5. 成功！Appium 应该已经连接。")
        driver.quit()

    except Exception as e:
        logger.error(f" 发生异常: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()