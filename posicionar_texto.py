

import fitz
import csv
import os
import re
import sys

# --- Configuracion ---
FUENTE_TTF     = "Body-Grotesque-Fit-Bold-trial.ttf"
TAMANO_FUENTE  = 33.8

CM_A_PUNTOS = 72 / 2.54

ANCHO_MAXIMO_TEXTO_CM = 16.58  # 0 = sin limite
ALTO_MAXIMO_TEXTO_CM  =1.43      # 0 = sin limite

COLOR = (39 / 255, 38 / 255, 102 / 255) #RGB

CENTRAR_HORIZONTAL = False
CENTRAR_VERTICAL   = False
POSICION_X_CM      = 8.64
POSICION_Y_CM      = 11.29

CSV_PATH       = "curso_git.csv"
PLANTILLA_PDF  = "ejemplo_git.pdf"
CARPETA_SALIDA = "certificados_git"
# ---------------------

def limpiar_nombre_archivo(nombre):
    """Elimina caracteres no validos para nombres de archivo en Windows."""
    nombre = nombre.strip()
    nombre = re.sub(r'[\\/:*?"<>|]', "_", nombre)
    return nombre


def leer_nombres_csv(csv_path):
    """Lee la columna 'nombre' del CSV y devuelve la lista de nombres."""
    nombres = []
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for fila in reader:
            nombre = fila.get("nombre", "").strip()
            if nombre:
                nombres.append(nombre)
    return nombres


def cargar_fuente(doc, page):
    font_buffer = None
    font_ref    = "AlexBrush"

    if os.path.exists(FUENTE_TTF):
        with open(FUENTE_TTF, "rb") as fh:
            font_buffer = fh.read()
        print(f"  [OK] Fuente cargada desde: {FUENTE_TTF}")
    else:
        for f in page.get_fonts(full=True):
            if "AlexBrush" in f[3] or "Alex" in f[3]:
                font_data = doc.extract_font(f[0])
                if font_data and font_data[3]:
                    font_buffer = font_data[3]
                    print("  [OK] Fuente extraida del PDF plantilla.")
                break

    # Si no se encontro en ninguna fuente, abortar
    if not font_buffer:
        print()
        print("  +======================================================+")
        print("  |  ERROR: No se encontro la fuente                     |")
        print("  |                                                      |")
        print("  |  Descarga AlexBrush-Regular.ttf y colócala en:      |")
        print(f"  |  {os.getcwd()[:48].ljust(48)}  |")
        print("  |                                                      |")
        print("  |  Descarga: fonts.google.com/specimen/Alex+Brush      |")
        print("  +======================================================+")
        print()
        sys.exit(1)

    return font_ref, font_buffer


def centrar_texto(page, font_ref, font_buffer, texto):
    """
    Inserta 'texto' centrado perfectamente en la pagina
    tanto horizontal como verticalmente.
    """
    ancho = page.rect.width
    alto  = page.rect.height

    font_obj = fitz.Font(fontbuffer=font_buffer)

    ancho_maximo = ANCHO_MAXIMO_TEXTO_CM * CM_A_PUNTOS
    alto_maximo = ALTO_MAXIMO_TEXTO_CM * CM_A_PUNTOS

    # Reduce la fuente si el texto supera alguna dimension configurada.
    tamano_fuente = TAMANO_FUENTE
    text_width = font_obj.text_length(texto, fontsize=tamano_fuente)
    text_height = (font_obj.ascender - font_obj.descender) * tamano_fuente
    escalas = []
    if ancho_maximo > 0:
        escalas.append(ancho_maximo / text_width)
    if alto_maximo > 0:
        escalas.append(alto_maximo / text_height)
    if escalas:
        tamano_fuente *= min(1, *escalas)
        text_width = font_obj.text_length(texto, fontsize=tamano_fuente)

    # Posicion horizontal
    x = (ancho - text_width) / 2 if CENTRAR_HORIZONTAL else POSICION_X_CM * CM_A_PUNTOS

    # Centro vertical usando metricas de la fuente
    ascender     = font_obj.ascender  * tamano_fuente   # positivo
    descender    = font_obj.descender * tamano_fuente   # negativo
    altura_glifo = ascender - descender
    y_center     = alto / 2
    y_baseline   = (
        y_center + ascender - altura_glifo / 2
        if CENTRAR_VERTICAL
        else POSICION_Y_CM * CM_A_PUNTOS
    )

    page.insert_text(
        (x, y_baseline),
        texto,
        fontname = font_ref,
        fontsize = tamano_fuente,
        color    = COLOR,
    )


def generar_certificado(plantilla_path, nombre, salida_path, font_ref, font_buffer):
    """Abre la plantilla y genera el certificado con el nombre centrado."""
    doc  = fitz.open(plantilla_path)
    page = doc[0]

    # Re-registrar la fuente en cada documento nuevo
    page.insert_font(fontname=font_ref, fontbuffer=font_buffer)

    centrar_texto(page, font_ref, font_buffer, nombre)

    doc.save(salida_path)
    doc.close()


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print("=" * 60)
    print("  Generador de Certificados --- Alex Brush 55.5")
    print("=" * 60)

    # Verificar archivos requeridos
    for archivo in [CSV_PATH, PLANTILLA_PDF]:
        if not os.path.exists(archivo):
            print(f"\n  [X] No se encontro el archivo: {archivo}")
            sys.exit(1)

    # Cargar fuente una sola vez (usando la plantilla como referencia)
    doc_ref  = fitz.open(PLANTILLA_PDF)
    page_ref = doc_ref[0]
    font_ref, font_buffer = cargar_fuente(doc_ref, page_ref)
    doc_ref.close()

    # Leer nombres del CSV
    nombres = leer_nombres_csv(CSV_PATH)
    total   = len(nombres)
    print(f"\n  [OK] {total} nombres encontrados en el CSV.")
    print(f"  [OK] Carpeta de salida: {CARPETA_SALIDA}\n")

    os.makedirs(CARPETA_SALIDA, exist_ok=True)

    exitos  = 0
    errores = []

    for i, nombre in enumerate(nombres, start=1):
        nombre_archivo = limpiar_nombre_archivo(nombre)
        salida_path    = os.path.join(CARPETA_SALIDA, f"{nombre_archivo}.pdf")
        try:
            generar_certificado(PLANTILLA_PDF, nombre, salida_path, font_ref, font_buffer)
            print(f"  [{i:>3}/{total}] OK   {nombre_archivo}.pdf")
            exitos += 1
        except Exception as e:
            print(f"  [{i:>3}/{total}] ERR  {nombre}: {e}")
            errores.append((nombre, str(e)))

    print("\n" + "-" * 60)
    print(f"  Certificados generados: {exitos}/{total}")
    if errores:
        print(f"  Errores ({len(errores)}):")
        for n, err in errores:
            print(f"    - {n}: {err}")
    print("-" * 60)
    print(f"\nListo! Revisa la carpeta: {CARPETA_SALIDA}\n")


if __name__ == "__main__":
    main()