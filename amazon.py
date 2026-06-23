from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import csv


driver = webdriver.Chrome()

class Amazon_Scraper:
    def __init__(self, driver):
        self.driver = driver
        driver.get("https://www.amazon.com/")
        self.prices = []
        self.links = []
        self.names = []

    def c_shopping(self):
        b_continue = self.driver.find_element(By.XPATH, "//span[@class='a-button-inner'].//button[@class='a-button-text']")
        self.driver.execute_script("arguments[0].click();", b_continue)


    def search(self, key):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input#twotabsearchtextbox"))).send_keys(key)
        s_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input#nav-search-submit-button")))
        self.driver.execute_script("arguments[0].click();", s_button)

    def open_first_product(self):
        product_link = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.a-link-normal.a-text-normal"))).get_attribute("href")
        self.driver.execute_script("window.open(arguments[0]);", product_link)

    def all_links(self):
        products = WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.s-main-slot div[data-component-type='s-search-result']")))
        for product in products:
            links = product.find_element(By.CSS_SELECTOR, "a.a-link-normal.a-text-normal").get_attribute("href")
            self.links.append(links)

    def product(self):
        
        products = WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.s-main-slot div[data-component-type='s-search-result']")))

        for product in products:
            try:
                name = product.find_element(By.CSS_SELECTOR, "h2 span").get_attribute("textContent")
                self.names.append(name)

            except:
                self.names.append("empty")

            try:
                
                price = product.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
                self.prices.append(price)
            
            except Exception as e:
                self.prices.append("empty")


    def file(self,file_name):
        with open(f"{file_name}.csv", "w", newline='', encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Price", "Name", "Link"])

            for i in range(len(self.names)):
                writer.writerow([self.prices[i], self.names[i], self.links[i]])


            # writer.writerows(zip(self.prices, self.names, self.links))
            
        
    def tab_one(self):
        all_tabs = self.driver.window_handles   
        self.driver.switch_to.window(all_tabs[0])

    def tab_two(self):
        all_tabs = self.driver.window_handles   
        self.driver.switch_to.window(all_tabs[1])
    


try:
    lap_top = Amazon_Scraper(driver)
    time.sleep(2)
    try:
        lap_top.c_shopping()
    except:
        pass
    about = input("what do you want to search? ")
    lap_top.search(about)
    lap_top.open_first_product()
    lap_top.tab_two()
    time.sleep(2)
    lap_top.tab_one()
    lap_top.product()
    lap_top.all_links()
    file_name = input("what do you want to make the file name? ")
    lap_top.file(file_name)
    




except Exception as e:
    print(f"ERROR here {e}")

finally:
    driver.quit()

