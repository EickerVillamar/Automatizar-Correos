# Automatizar-Correos

Practica de automatizacion: funcion para clasificar y responder automaticamente
correos repetitivos segun palabras clave (soporte, facturacion, reclamo, general).

## Flujo automatizado

1. Definicion de la funcion (`src/email_responder.py`).
2. Pruebas unitarias (`tests/test_email_responder.py`).
3. Integracion continua con GitHub Actions (`.github/workflows/python-ci.yml`),
   que instala dependencias y ejecuta las pruebas en cada push/PR a `main`.

## Uso local

```bash
python -m venv .venv
./.venv/Scripts/activate
pip install -r requirements.txt
python -m pytest -v
```
