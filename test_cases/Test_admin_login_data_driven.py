
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from utilities.custom_logger import Log_Maker
from utilities import excel_utils
from base_pages import Admin_login_page
from utilities.read_properties import Read_Config


class Test_02_Admin_login_data_driven:
    Admin_page_url = Read_config.get_Admin_page_url()
    logger = Log_Maker.log_gen()
    path = "//test_datas//Data driven_test_login.xlsx"
    status_list=[]



    def test_valid_login_data_driven(self,setup):
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.Admin_page_url)
        self.admin_lp = Admin_login_Page(self.driver)

        self.rows = excel_utils.getcolumncount(self.path, "Sheet1")
        print("number of rows:", self.rows)


        for r in range(2, rows+1):
            self.excel_utils.readdata(self.path, "Sheet1", r, 1)
            self.excel_utils.readdata(self.path,"Sheet1", r, 2)
            self.excel_utils.readdata(self.path,"Sheet1", r, 3)
            self.admin_lp.enter_username(self.username)
            self.admin_lp.enter_password(self.password)
            self.admin_lp.click_login()
            time.sleep(10)

            act_title = self.driver.title
            exp_title = "Dashboard / nopCommerce administration"

            if act_title == exp_title:
                if self.exp_login == "yes":
                    self.logger.info("------------------test case passed--------------------")
                    self.status_list.append('passed')
                    self.admin_lp.logout()
                elif self.exp_login == "no":
                    self.logger.info("------------------test case failed---------------------")
                    self.ststus_list.append("failed")
                    self.admin_lp.logout()
            elif act_title != exp_title:
                if self.exp_login == "yes":
                    self.logger.info("---------------------test case failed----------------------")
                    self.status_list.append('failed')
                elif self.exp_login == "no":
                    self.logger.info("--------------------test case passed---------------------")
                    self.status_list.append("passed")


        print(" status list is:", self.status_list)

        if "failed" in status_list:
            self.logger.info("admin login testing has failed")
            assert False
        else:
            self.logger.info("admin login testing has passed")
            assert True
























