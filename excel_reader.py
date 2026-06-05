"""Módulo para leer datos de Excel con pandas."""

import sys
import pandas as pd
from config import EXCEL_PATH, HOJA, REQUIRED_COLUMNS
from logger_config import log


def leer_excel():
    log.info(f"Leyendo Excel: {EXCEL_PATH}")
    try:
        df = pd.read_excel(EXCEL_PATH, sheet_name=HOJA, dtype=str)
    except FileNotFoundError:
        log.error(f"No se encontró el archivo: {EXCEL_PATH}")
        sys.exit(1)

    df.columns = df.columns.str.strip()
    df = df.dropna(subset=REQUIRED_COLUMNS).reset_index(drop=True)
    log.info(f"  → {len(df)} registros encontrados")
    return df
