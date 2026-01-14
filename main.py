from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class PracticeFormBot:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def type(self, xpath, text):
        el = self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
        el.clear()
        el.send_keys(text)

    def click(self, xpath):
        el = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        el.click()

    def upload(self, xpath, path):
        el = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        el.send_keys(path)

# ===== Configurações do Chrome =====
options = Options()
options.add_experimental_option("detach", True)  

service = Service()  

driver = webdriver.Chrome(service=service, options=options)

url = "https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"
driver.get(url)

bot = PracticeFormBot(driver)

bot.type('//input[@id="name"]', "Miguel")
bot.type('//input[@id="email"]', "miguel@gmail.com")
bot.click('/html/body/main/div/div/div[2]/form/div[3]/div/div/div[1]/input')
bot.type('/html/body/main/div/div/div[2]/form/div[4]/div/input', "22998341055")
bot.type('/html/body/main/div/div/div[2]/form/div[5]/div/input', "17042001")
bot.type('/html/body/main/div/div/div[2]/form/div[6]/div/input', "Minhas subjeções")
bot.click('/html/body/main/div/div/div[2]/form/div[7]/div/div/div[2]/input')
bot.upload('/html/body/main/div/div/div[2]/form/div[8]/div/div/input', r"D:\Voip\BOT\eu.jpeg")
bot.type('/html/body/main/div/div/div[2]/form/div[9]/div/textarea', "Meu endereço")
bot.click('/html/body/main/div/div/div[2]/form/div[10]/div/div[1]/select/option[3]')
bot.click('/html/body/main/div/div/div[2]/form/div[10]/div/div[2]/select/option[2]')
bot.click('/html/body/main/div/div/div[2]/form/div[11]/input')


time.sleep(10)
driver.quit()
print("Automação finalizada com sucesso!")