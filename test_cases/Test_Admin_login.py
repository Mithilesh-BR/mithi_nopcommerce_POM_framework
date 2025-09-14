
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from base_pages.Admin_login_page import Admin_login_page
from utilities.read_properties import Read_Config


class Test_01_Admin_login:

    Admin_page_url = Read_Config.get_Admin_page_url()
    username = Read_Config.get_username()
    password = Read_Config.get_password()
    invalid_username = Read_Config.get_invalid_username()
    logger = Log_Maker.log_gen()



    def test_verify_page_title (self,setup):

        self.logger.info("******************___test_verify_page_title_started___**************")
        self.driver = setup
        self.driver.get(self.Admin_page_url)

        act_title = self.driver.title
        exp_title = "nopCommerce demo store. Login"

        if act_title == exp_title:
            self.logger.info("************__title_passed__************************")
            assert Truep
            self.driver.close()

        else:
            self.driver.save_screenshot("\\screenshots\\verify_page_title.png")
            self.logger.info("***********************_title_failed_***********************")
            self.driver.close()
            assert False




    def test_valid_admin_login(self, setup):
        self.logger.info("********************8****test_valid_admin_login*****************")
        self.driver = setup
        self.driver.get(self.Admin_page_url)
        self.admin_lp = Admin_login_page(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()

        act_dashboard_test = self.driver.find_element(By.XPATH,"//div[@class='content-header']/h1")

        if act_dashboard_text == "Dashboard":
            self.logger.info("***************************valid_login_passed******************")
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\screenshots\\test_admin_login_fail.png")
            self.logger.info("***************************valid_login_failed******************")
            self.driver.close()
            assert False




    def test_invalid_admin_login(self, setup):
        self.logger.info("*************************invalid_login_started**********************")
        self.driver = setup
        self.driver.get(self.Admin_page_url)
        self.admin_lp = Admin_login_page(self.driver)
        self.admin_lp.enter_username(self, username)
        self.admin_lp.enter_password(self, password)
        self.admin_lp.click_login()

        error_message = self.driver.find_element(By.XPATH,"//li").text

        if error_message == "No customer account found":
            self.logger.info("********************invalid_login_passed************************")
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot("\\screenshots\\test_invalid_admin_login.png")
            self.logger.info("*****************invalid_login_failed***************************")
            self.driver.close()
            assert False








