"""Funcionalidad específica del portal AFIP / Portal IVA."""

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from logger_config import log
from config import URL_LOGIN, TIMEOUT
from wait_utils import escribir, esperar_click


def login(driver, cuit_acceso, clave):
    """Login en 2 pasos: CUIT → Siguiente → Clave → Ingresar."""
    log.info(f"  [LOGIN] CUIT acceso: {cuit_acceso}")
    driver.get(URL_LOGIN)

    escribir(driver, By.ID, "F1:username", cuit_acceso)
    esperar_click(driver, By.ID, "F1:btnSiguiente").click()
    time.sleep(1.5)

    escribir(driver, By.ID, "F1:password", clave)
    esperar_click(driver, By.ID, "F1:btnIngresar").click()
    time.sleep(2)

    try:
        WebDriverWait(driver, TIMEOUT).until(
            lambda d: "portalcf" in d.current_url
                      or "mis-servicios" in d.current_url
                      or "home" in d.current_url
        )
        log.info("  [LOGIN] ✅ Ingreso exitoso")
        return True
    except TimeoutException:
        try:
            msg = driver.find_element(By.CLASS_NAME, "hints").text.strip()
            log.warning(f"  [LOGIN] ❌ Error AFIP: {msg}")
        except Exception:
            log.warning("  [LOGIN] ❌ No se pudo confirmar el ingreso")
        return False


def ir_portal_iva(driver):
    """Busca y abre el servicio Portal IVA desde el home de AFIP."""
    log.info("  [PORTAL IVA] Buscando servicio...")
    try:
        buscador = esperar_click(driver, By.ID, "buscadorInput", timeout=10)
        buscador.clear()
        buscador.send_keys("Portal IVA")
        time.sleep(1.5)

        resultado = esperar_click(driver, By.PARTIAL_LINK_TEXT, "Portal IVA", timeout=10)
        resultado.click()
        time.sleep(3)
        log.info("  [PORTAL IVA] ✅ Servicio abierto")
        return True
    except TimeoutException:
        try:
            link = esperar_click(driver, By.PARTIAL_LINK_TEXT, "Portal IVA", timeout=5)
            link.click()
            time.sleep(3)
            log.info("  [PORTAL IVA] ✅ Servicio abierto (fallback)")
            return True
        except Exception:
            log.warning("  [PORTAL IVA] ❌ No se encontró el servicio")
            return False


def seleccionar_juridica(driver, cuit_juridico):
    """Selecciona la persona jurídica cuando el acceso no es total."""
    log.info(f"  [JURÍDICA] Seleccionando CUIT: {cuit_juridico}")
    try:
        selector = esperar_click(driver, By.PARTIAL_LINK_TEXT, cuit_juridico, timeout=10)
        selector.click()
        time.sleep(2)
        log.info("  [JURÍDICA] ✅ Persona jurídica seleccionada")
        return True
    except TimeoutException:
        log.warning("  [JURÍDICA] ⚠️  No se encontró el selector (se ajustará al ver el portal)")
        return False


def cerrar_sesion(driver):
    try:
        boton = esperar_click(driver, By.PARTIAL_LINK_TEXT, "Salir", timeout=5)
        boton.click()
        time.sleep(1)
    except Exception:
        driver.get("https://auth.afip.gob.ar/contribuyente_/logout")
        time.sleep(1)
    log.info("  [SESIÓN] Cerrada correctamente")
