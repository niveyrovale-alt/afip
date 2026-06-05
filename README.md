# AFIP Portal IVA Automation

Este proyecto automatiza el acceso al Portal IVA de AFIP utilizando Selenium y datos recibidos desde un archivo Excel.

## Estructura de archivos

- `afip.py`: punto de entrada principal del script.
- `config.py`: variables de configuración y rutas.
- `logger_config.py`: configuración del logger.
- `excel_reader.py`: lectura de datos desde el archivo Excel.
- `driver_factory.py`: creación y configuración del driver de Selenium.
- `wait_utils.py`: helpers de esperas y escritura en campos.
- `afip_portal.py`: funciones específicas del login y navegación en el portal.
- `processor.py`: proceso por cliente y generación del reporte final.

## Requisitos

- Python 3.8+
- Selenium
- webdriver-manager
- pandas

## Instalación

```bash
pip install selenium webdriver-manager pandas
```

## Uso

Asegurate de configurar el archivo `config.py` con la ruta correcta de `EXCEL_PATH` y los datos del archivo Excel.

Ejecutar:

```bash
python afip.py
```

## Excel esperado

El archivo de Excel debe contener al menos las columnas:

- `CUIT acceso`
- `Clave`
- `Cliente`
- `CUIT`
- `acceso total`
- `Periodo`
- `Mes`

## Salida

- Genera un archivo de reporte `reporte_YYYYMMDD_HHMMSS.xlsx`.
- Crea un archivo de log con nombre similar `log_YYYYMMDD_HHMMSS.txt`.
