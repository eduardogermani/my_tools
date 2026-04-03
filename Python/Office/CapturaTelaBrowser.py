#!/usr/bin/python
# -*- coding: cp1252 -*-

#Printscreen do google maps
#
# instrucoes do http://selenium-python.readthedocs.io/installation.html#downloading-python-bindings-for-selenium
#
# Primeiro, instalar o Selenium - C:\pip install selenium
# Segundo, baixar o selenium server (geckodriver): https://github.com/mozilla/geckodriver/releases
#        so funcionou a versao 0.20, a 0.21 deu pau no refresh do browser
# terceiro, colocar o executável baixado no diretório do path, por exemplo, c:\python35 
#
from selenium import webdriver
import time

delay = 20 # seconds
#from selenium.webdriver.support.ui import WebDriverWait
#from selenium.webdriver.support import expected_conditions as EC
#from selenium.webdriver.common.by import By
#from selenium.common.exceptions import TimeoutException

browser = webdriver.Firefox()
#browser.get("https://www.google.com.br/maps/@-23.5646128,-46.7123723,12z/data=!5m1!1e1?hl=pt-BR")
for j in range(2):
    try:
        #browser.implicitly_wait(10)
        browser.get("https://www.google.com.br/maps/@-23.5646128,-46.7123723,12z/data=!5m1!1e1?hl=pt-BR");
        browser.save_screenshot("c:/python35/shot"+time.strftime("%Y-%m-%d_%H-%M-%S")+".png")
        time.sleep(delay)
        #browser.refresh()
    except Exception as e:
        print(e)

browser.quit()
#elem = browser.find_element_by_link_text("pagehide")
#print(elem.get_attribute("id"))
#print(elem.get_property("id"))

'''
try:
    myElem = WebDriverWait(browser, delay).until(EC.presence_of_element_located((By.ID, 'IdOfMyElement')))
    print("Page is ready!")
except TimeoutException:
    print("Loading took too much time!")
'''