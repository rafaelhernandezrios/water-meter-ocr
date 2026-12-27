# Water meter OCR

Capture JPEG frames over serial or process an existing folder of meter photos with OpenCV and Tesseract. The default crop targets a three-digit display. Adjust it for your own camera.

## Lectura sin dispositivo

Instala Tesseract OCR por separado y verifica que `tesseract --version` funcione. Desde la raíz del proyecto:

```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python image_processing.py --input Dataset --roi 185 70 50 25 --no-plot
```

Coloca fotos JPG o PNG en `Dataset` o indica otra carpeta. Los cuatro valores son x, y, ancho y alto en píxeles desde la esquina superior izquierda. Omite `--no-plot` para mostrar la gráfica.

El script ordena por nombre y aplica un filtro basado en lecturas consecutivas. Usa nombres con fecha y hora, compara los valores con una lectura manual y revisa los reinicios del contador. El filtro puede descartar lecturas válidas.

## Serial capture

```bash
python capture.py --port COM10 --baud 115200
# Alternatively, preview frames and press q to quit
python RealTime.py --port COM10
```

Replace COM10 with your device path. Both modes save timestamped files to `Dataset/`. Each frame consists of ASCII `STARTIMG`, a four-byte little-endian payload size, the JPEG bytes (up to 16 MiB) and ASCII `ENDIMG`. Stop capture with Ctrl+C.

The separate [Flask upload interface](app.py) uses `static/uploads/`. Review images for identifying details before sharing. The offline OCR script does not require the web server.
