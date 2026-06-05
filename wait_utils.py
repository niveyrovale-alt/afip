"""Helpers para esperas y acciones de Selenium."""

import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from logger_config import log
from config import TIMEOUT


def esperar(driver, by, selector, timeout=TIMEOUT):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, selector))
    )


def esperar_click(driver, by, selector, timeout=TIMEOUT):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((by, selector))
    )


def escribir(driver, by, selector, texto):
    campo = esperar_click(driver, by, selector)
    campo.clear()
    campo.send_keys(str(texto))
    time.sleep(0.3)
