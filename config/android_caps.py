import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

APK_PATH = os.path.join(BASE_DIR, "mobile", "mydemoapp.apk")

ANDROID_CAPS = {
    "platformName": "Android",
    "automationName": "UiAutomator2",
    "deviceName": "Android Emulator",
    "app": APK_PATH,
    "noReset": False
}