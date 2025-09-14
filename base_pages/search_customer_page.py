
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

class search_customer_page:
    email_id = "SearchEmail"
    first_name_id = "SearchFirstName"
    last_name_id = "SearchLastName"
    company_id = "SearchCompany"
    search_id = "search-customers"


    def __init__(self,driver):
        self.driver = webdriver.Chrome()

    def enter_email(self, email):
        self.driver.find_element(By.ID,self.email_id).clear()
        self.driver.find_element(By.ID, self.email_id).send_keys(email)

    def enter_firstname(self, firstname):
        self.driver.find_element(By.ID,self.first_name_id).clear()
        self.driver.find_element(By.ID, self.first_name_id).send_keys(firstname)

    def enter_lastname(self, lastname):
        self.driver.find_element(By.ID, self.last_name_id).clear()
        self.driver.find_element(By.ID, self.last_name_id).send_keys(lastname)

    def company_name(self, companyname):
        self.driver.find_element(By.ID, self.last_name_id).clear()
        self.driver.find_element(By.ID, self.company_id).send_keys(companyname)

    def click_search(self):
        self.driver.find_element(By.ID, self.search_id).click()





