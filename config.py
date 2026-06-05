"""Configuración global del proyecto AFIP."""

from datetime import datetime

EXCEL_PATH = r"C:\Users\Usuario\Desktop\BAJADA DE LIBROS\credenciales.xlsx"
HOJA = 0
TIMEOUT = 20

URL_LOGIN = "https://auth.afip.gob.ar/contribuyente_/login.xhtml"
URL_PORTAL = "https://www.afip.gob.ar/mis-servicios/home/"

LOG_FILE = f"log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

REQUIRED_COLUMNS = ["CUIT acceso", "Clave"]
