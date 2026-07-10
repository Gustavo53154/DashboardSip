# Dashboard Participacion SIP - Plaza Vea La Molina

Dashboard interactivo que lee los datos directamente de un Google Sheet (formulario de respuestas).

## Como usar

### Opcion 1: Doble clic (Windows)
1. Doble clic en `iniciar_dashboard.bat`
2. Se abrira el navegador automaticamente

### Opcion 2: Manual
1. Abre una terminal en esta carpeta
2. Ejecuta: `python -m http.server 8765`
3. Abre en el navegador: http://localhost:8765/dashboard_sip.html

## Por que necesita servidor local?

El navegador bloquea peticiones a Google Sheets desde archivos locales (`file://`) por seguridad (CORS). Al servir el HTML desde `http://localhost:8765` se permite la conexion al Google Sheet.

## Fuente de datos

- Google Sheet: `1Bkw3HAiAPGknqowtSOFF1T1deBXiBLkRuIJcftKrFWU`
- El dashboard lee los datos cada vez que se abre o al pulsar "Actualizar"
- No descarga nada: los datos siempre vienen en vivo del Sheet

## Columna de fecha

En `build_dashboard.py` linea 15:
```python
USE_TIMESTAMP = False  # False = 'Fecha' para pruebas, True = 'Marca temporal' para producto final
```

- Pruebas: `USE_TIMESTAMP = False` (usa columna "Fecha")
- Producto final: `USE_TIMESTAMP = True` (usa columna "Marca temporal")

## Archivos

- `dashboard_sip.html` - Dashboard final
- `build_dashboard.py` - Genera el HTML (no descarga datos)
- `iniciar_dashboard.bat` / `iniciar_dashboard.py` - Inicia servidor local
- `fill_form.py` - Script original para llenar el formulario de pruebas
- `make_dashboard.py` - Generador del mockup estatico
