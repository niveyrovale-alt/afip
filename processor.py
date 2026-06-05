"""Procesa cada cliente y genera el reporte final."""

import time
import pandas as pd
from logger_config import log
from driver_factory import crear_driver
from afip_portal import login, ir_portal_iva, seleccionar_juridica, cerrar_sesion


def procesar(df):
    resultados = []
    driver = crear_driver()

    try:
        for i, fila in df.iterrows():
            cliente = fila.get("Cliente", "")
            cuit = str(fila.get("CUIT", "")).strip()
            clave = str(fila.get("Clave", "")).strip()
            cuit_acceso = str(fila.get("CUIT acceso", "")).strip()
            acceso_total = str(fila.get("acceso total", "si")).strip().lower()
            mes = fila.get("Mes", "")

            log.info(f"\n{'─'*55}")
            log.info(f"Registro {i+1}/{len(df)} | Cliente: {cliente} | Período: {mes}")

            ok_login = login(driver, cuit_acceso, clave)
            if not ok_login:
                resultados.append({
                    "Cliente": cliente,
                    "CUIT": cuit,
                    "Login": "ERROR",
                    "Portal IVA": "-",
                    "Jurídica": "-",
                    "Mes": mes,
                })
                continue

            ok_portal = ir_portal_iva(driver)
            ok_juridica = "-"
            if ok_portal and acceso_total == "no":
                ok_juridica = "OK" if seleccionar_juridica(driver, cuit) else "ERROR"

            resultados.append({
                "Cliente": cliente,
                "CUIT": cuit,
                "Login": "OK" if ok_login else "ERROR",
                "Portal IVA": "OK" if ok_portal else "ERROR",
                "Jurídica": ok_juridica,
                "Mes": mes,
            })

            cerrar_sesion(driver)
            time.sleep(2)

    finally:
        driver.quit()

    return resultados


def reporte(resultados):
    df_r = pd.DataFrame(resultados)
    nombre = f"reporte_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df_r.to_excel(nombre, index=False)
    log.info(f"\n{'═'*55}")
    log.info("RESUMEN")
    log.info(f"  Total      : {len(df_r)}")
    log.info(f"  Login OK   : {(df_r['Login']=='OK').sum()}")
    log.info(f"  Login ERROR: {(df_r['Login']=='ERROR').sum()}")
    log.info(f"  Reporte    : {nombre}")
    log.info(f"{'═'*55}")
