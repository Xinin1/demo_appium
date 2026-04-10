
def get_devices():
    caps = {
        "platformName": "Android",
        "platformVersion": "12",
        "deviceName": "6ER9K23B09002310",
        "appPackage": "com.lufei.app",
        "appActivity": "com.pico.live.app.entrance.MainActivity",
        "noReset": True,
        "unicodeKeyboard": True,
        "resetKeyboard": True,
    }
    appium_url = "http://127.0.0.1:4723"
    return caps, appium_url


