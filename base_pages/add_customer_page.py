
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service


class add_customer_page:

    customer_xpath = "// a[ @ href = '#'] // p[contains(text(), 'Customers')]"
    nv_customer_xpath = "//a[@href="/Admin/Customer/List"]//p[contains(text(),'Customers')]"
    add_customer_xpath = "//i[@class='fas fa-square-plus']"
    email_id = "Email"
    pass_id = "Password"
    firstname_id = "FirstName"
    lastname_id = "LastName"
    gender_male_id = "Gender_Male"
    gender_female_id = "Gender_Female"
    comapany_id = "Company"
    tax_exempt_id = "IsTaxExempt"
    newsletter_text_xpath = "//div[@class='input-group-append']//input[@role='searchbox']"
    cusrole_xpath = "//div[@class='input-group']//li[@class='select2-selection__choice']"
    vendor_manager_id = "VendorId"
    active_checkbox_xpath = "//input[@id='Active']"
    must_change_password_xpath = "//input[@id='MustChangePassword']"
    admin_comment_id = "AdminComment"
    save_text_xpath = "//button[@name='save']"



    def __init__(self, driver):
        self.driver = driver

    def click_customer(self):
        self.driver.find_element(By.XPATH,self.customer_xpath).click()

    def click_customer_menuoption(self):
        self.driver.find_element(By.XPATH,self.nv_customer_xpath).click()

    def click_addnew(self):
        self.driver.find_element(By.XPATH, self.add_customer_xpath).click()

    def enter_email(self,email):
        self.driver.find_element(By.ID,self.email_id).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(By.ID,self.pass_id).send_keys(password)

    def enter_firstname(self, firstname):
        self.driver.find_element(By.ID,self.firstname_id).send_keys(firstname)

    def enter_lastname(self, lastname):
        self.driver.find_element(By.ID,self.lastname_id).send_keys(lastname)

    def select_gender(self, gender):
        if gender == 'Male':
        self.driver.find_element(By.ID,self.gender_male_id).click()
        elif gender == 'Female':
        self.driver.find_element(By.ID,self.gender_female_id).click()
        else:
        self.driver.find_element(By.ID,self.gender_female_id).click()

    def enter_companyname(self,companyname):
        self.driver.find_element(By.ID,self.comapany_id).send_keys(companyname)

    def select_tax_exempt(self):
        self.driver.find_element(By.ID,self.tax_exempt_id).click()

    def enter_newsletter(self,value):
        self.driver.find_element(By.XPATH,self.newsletter_text_xpath).click()
        if value == "nopCommerce admin demo store":
            self.driver.find_element(By.XPATH,self.newsletter_text_xpath).click()

    def enter_customerrole(self, role):
        self.driver.find_element(By.XPATH, self.cusrole_xpath).click()
        if role == "Administrators":
            self.driver.find_element(By.XPATH,"//li[@id='select2-SelectedCustomerRoleIds-result-4jqx-1']").click()
        elif role == "Guests":
            self.driver.find_element(By.XPATH,"//li[@id='select2-SelectedCustomerRoleIds-result-vqsr-4']").click()
        elif role == "Forum Moderators":
            self.driver.find_element(By.XPATH,"//li[@id='select2-SelectedCustomerRoleIds-result-w8om-2']").click()
        elif role == "vendor":
            self.driver.find_element(By.XPATH,"//li[@id='select2-SelectedCustomerRoleIds-result-qd6s-5']").click()
        elif role == "Registered":
            pass
        else:
            self.driver.find_element(By.XPATH, "//li[@id='select2-SelectedCustomerRoleIds-result-4jqx-1']").click()

    def enter_managervendor(self,value):
        if value == "Not a vendor":
            dropdown = select(self.driver.find_element(By.ID,self.vendor_manager_id)
            dropdown.select_by_visible_text(value)
        elif value == "vendor 1":
            dropdown = select(self.driver.find_element(By.ID,self.vendor_manager_id)
            dropdown.select_by_visible_text(value)
        elif value == "vendor 2":
            dropdown = select(self.driver.find_element(By.ID,self.vendor_manager_id)
            dropdown.select_by_visible_text(value)
        else:
            dropdown = select(self.driver.find_element(By.ID, self.vendor_manager_id)
            dropdown.select_by_visible_text(value)


    def select_active(self):
        self.driver.find_element(By.XPATH,self.active_checkbox_xpath).click()

    def select_customer_change_password(self):
        self.driver.find_element(By.XPATH,self.must_change_password_xpath).click()

    def enter_admin_content(self, admincomment):
        self.driver.find_element(By.XPATH,self.admin_comment_id).send_keys("admincomment")

    def click_save(self):
        self.driver.find_element(By.XPATH, self.save_text_xpath).click()

