"""Punto de entrada para la automatización AFIP - Portal IVA."""

from logger_config import log
from excel_reader import leer_excel
from processor import procesar, reporte


def main():
    log.info("=" * 55)
    log.info("  AUTOMATIZACIÓN AFIP - PORTAL IVA")
    log.info("=" * 55)

    df = leer_excel()
    resultados = procesar(df)
    reporte(resultados)


if __name__ == "__main__":
    main()
