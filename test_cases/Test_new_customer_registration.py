import string
import time
import random
from selenium import webdriver
from base_pages.add_customer_page import add_customer_page
from base_pages.Admin_login_page import Admin_login_page
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker



class Test_03_new_customer_registration:
    Admin_page_url = Read_Config.get_Admin_page_url()
    username = Read_Config.get_username()
    password = Read_Config.get_password()
    logger = Log_Maker.log_gen()


    def add_new_customer(self,setup):
        self.logger.info('-----------------------------login started-----------------------------------')

        self.driver = setup
        self.driver.get(self.Admin_page_url)
        self.driver.complictly_wait(10)
        self.driver.maximize_window()
        self.admin_lp = Admin_login_page(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()

        self.logger.info('-----------------------------login passed-----------------------------------')

        self.add_customer = add_customer_page(self, driver)
        self.add_customer.click_customer()
        self.add_customer.click_customer_menuoption()
        self.add_customer.click_addnew()

        email = generate_random_emails()

        self.add_customer.enter_email(email)
        self.add_customer.enter_password("Test@123")
        self.add_customer.firstname_id("Mithilesh")
        self.add_customer.lastname_id("ramulu")
        self.add_customer.select_gender("Male")
        self.add_customer.enter_companyname("Dell technologies")
        self.add_customer.select_tax_exempt()
        self.add_customer.enter_newsletter("nopCommerce admin demo store")
        self.logger.info('--------------------newsletter_entered-----------------------------')
        self.add_customer.enter_customerrole("Guests")
        self.add_customer.enter_managervendor("vendor 2")
        self.add_customer.select_active()
        self.add_customer.select_customer_change_password()
        self.add_customer.enter_admin_content("Enter comment through automation is impressive and self satisfying for learning python")
        self.add_customer.click_save()
        time.sleep(8)

        customer_register_success_text = "The new customer has been added successfully."
        register_xpath.text = self.driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissable']").text

        if customer_register_success_test in register_xpath.text:
            assert True
            self.logger.info('--------------------register_success-----------------------------')
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\screenshots\\new_customer_register_failure.png")
            self.logger.info('--------------------register_fail-----------------------------')
            self.driver.close()
            assert False









def generate_random_email():
    username = " ".join(random.choice(string.ascii_lowercase + string.digits, k=8))
    domain = random.choice(['gmail.com','yahoo.com','outlook.com','example.com'])
    return f"{username}@{domain}"