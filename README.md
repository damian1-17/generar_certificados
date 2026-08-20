# Generador de Certificados (`posicionar_texto.py`)

Este script en Python automatiza la generación de certificados en formato PDF, tomando una plantilla base y agregando los nombres de los participantes desde un archivo CSV.

## Requisitos Previos

1. **Python 3.x**: Asegúrate de tener Python instalado en tu sistema.
2. **PyMuPDF (`fitz`)**: Esta librería es necesaria para manipular los archivos PDF.
   Puedes instalarla ejecutando:
   ```bash
   pip install PyMuPDF
   ```

## Archivos Necesarios

Para que el script funcione correctamente, debes asegurarte de tener los siguientes archivos en el mismo directorio donde se encuentra el script:

- **Archivo CSV (`curso_git.csv`)**: Debe contener al menos una columna llamada `nombre`, la cual incluye los nombres de las personas a las que se les generará el certificado. Asegúrate de guardarlo con codificación UTF-8.
- **Plantilla PDF (`ejemplo_git.pdf`)**: El certificado base (sin nombre) sobre el cual el script escribirá los nombres.
- **Fuente TTF (`Body-Grotesque-Fit-Bold-trial.ttf`)**: El archivo de fuente que se usará para escribir el nombre. Si no se encuentra este archivo, el script intentará extraer una fuente llamada "AlexBrush" de la plantilla PDF.

*(Los nombres de estos archivos se pueden cambiar en la sección de "Configuración" del script).*

## Cómo Ejecutar el Script

1. Abre una terminal o línea de comandos.
2. Navega hasta la carpeta donde se encuentra el script (el script también intenta cambiar a su propio directorio automáticamente).
3. Ejecuta el siguiente comando:
   ```bash
   python posicionar_texto.py
   ```

Al finalizar, el script creará una carpeta llamada `certificados_git` (o la que hayas configurado) y guardará todos los PDFs generados allí, nombrados automáticamente según el nombre de cada persona.

## Configuración Personalizada

Si abres el archivo `posicionar_texto.py` con cualquier editor de texto, verás en la parte superior una sección llamada **`--- Configuracion ---`**. Puedes modificar las siguientes variables para adaptar el script a tus necesidades:

- **Archivos y Carpetas**:
  - `CSV_PATH`: Nombre o ruta de tu archivo CSV (ej. `"curso_git.csv"`).
  - `PLANTILLA_PDF`: Nombre de tu archivo PDF base (ej. `"ejemplo_git.pdf"`).
  - `CARPETA_SALIDA`: Nombre de la carpeta donde se guardarán los resultados (ej. `"certificados_git"`).

- **Fuente y Texto**:
  - `FUENTE_TTF`: Archivo de la fuente que deseas usar.
  - `TAMANO_FUENTE`: Tamaño base de la letra.
  - `COLOR`: Color del texto en formato RGB, con valores entre 0 y 1 (ej. `(39 / 255, 38 / 255, 102 / 255)`).
  - `ANCHO_MAXIMO_TEXTO_CM` y `ALTO_MAXIMO_TEXTO_CM`: Límites en centímetros para el tamaño del texto. Si el nombre es muy largo y excede esto, la fuente se reducirá automáticamente. (Usa `0` para no poner límite).

- **Posicionamiento**:
  - `CENTRAR_HORIZONTAL` y `CENTRAR_VERTICAL`: Cámbialos a `True` si deseas que el script centre el texto automáticamente en relación a la página entera.
  - `POSICION_X_CM` y `POSICION_Y_CM`: Si las opciones de centrado automático están en `False`, estas variables definen las coordenadas X e Y exactas (en centímetros) donde se escribirá el texto.
