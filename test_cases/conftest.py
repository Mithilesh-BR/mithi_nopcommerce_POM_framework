

import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser",
                     action = "store" ,
                     default = "chrome" ,
                     help = "choose browser : chrome or firefox or edge")

def browesr(request):
    return request.config.getoption("--browser")


def setup(browser):
    global driver

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "firefox":
        driver = webdriver.Firefox()

    elif browser == "Edge":
        driver = webdriver.Edge()

    else:
        raise ValueError("unsupported browser")

    return driver







