import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def test_login(driver):
# NETTOYAGE SÉCURITÉ :
# On supprime les chaînes
# de caractères secrètes en dur.
    url = os.environ.get("APP_URL")
    username = os.environ.get("APP_USER_NAME")
    password = os.environ.get("APP_PASSWORD")
    driver.get(url + "/login")
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-submit").click()
    # Critère de succès
    loggedas = driver.find_element(By.ID, "loggedas")
    assert username in loggedas.text