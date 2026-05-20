import getpass
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import selenium.common.exceptions as e


class DriverSetup:
    def __init__(self):
        BASE_PATH = os.path.join(os.getcwd())
        self.DOWNLOAD_PATH = os.path.join(BASE_PATH, "downloads_reports_Weekly")
        DRIVER_PATH = "C:\\Users\\{}\\AppData\\Local\\Google\\Chrome\\User Data".format(getpass.getuser())
        EXECUTABLE_PATH = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        self.BROWSER_DATA = os.path.join(BASE_PATH, "browser_data")

    def getDriver(self):
        options = webdriver.ChromeOptions()
        pref = {
            "download.default_directory": self.DOWNLOAD_PATH,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": "false",
        }
        options.add_experimental_option('prefs', pref)
        options.add_argument("start-maximized")
        options.add_argument("--disable-web-security")
        # options.add_argument("--allow-running-insecure-content")

        # options.add_experimental_option("excludeSwitches", ["enable-automation"])
        # options.add_experimental_option('useAutomationExtension', False)

        # options.add_argument(f"--user-data-dir={BROWSER_DATA}")
        options.add_experimental_option('excludeSwitches', ['enable-logging'])

        # driver = webdriver.Chrome(executable_path=EXECUTABLE_PATH, options=options)
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

        return driver


if __name__ == '_main_':
    d = DriverSetup()
    driver = d.getDriver()