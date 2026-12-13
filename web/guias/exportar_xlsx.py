"""Exporta los registros REG de BEAIF a XLSX con hoja de instrucciones y hoja de datos.

Las columnas se definen en guias/registros_beaif.py. Sin datos de ejemplo: solo encabezados,
validaciones de lista y formato. Los colores salen de tokens.css por nombre.
"""

from pathlib import Path

from exportar_docx import leer_tokens
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

FILAS_CON_FORMATO = 200


def exportar(meta: dict, definicion: dict, ruta: Path, tokens_css: Path) -> None:
    c = leer_tokens(tokens_css)
    morado, tinte, linea = c["brand-purple"], c["purple-tint-light"], c["neutral-300"]
    titulo = Font(name="Manrope", size=16, bold=True, color=morado)
    negrita = Font(name="Inter", size=10, bold=True)
    normal = Font(name="Inter", size=10)
    ajuste = Alignment(wrap_text=True, vertical="top")
    borde = Border(bottom=Side(style="thin", color=linea))

    libro = Workbook()
    hoja = libro.active
    hoja.title = "Instrucciones"
    hoja.sheet_view.showGridLines = False
    hoja.column_dimensions["A"].width = 26
    hoja.column_dimensions["B"].width = 90
    hoja["A1"] = f"{meta['codigo']} · {meta['titulo']}"
    hoja["A1"].font = titulo
    hoja["A2"] = meta["eyebrow"]
    hoja["A2"].font = Font(name="Inter", size=10, color=morado)
    fila = 4
    for etiqueta, texto in (
        ("Propósito", definicion["proposito"]),
        ("Responsable", definicion["responsable"]),
        ("Actualización", definicion["actualizacion"]),
        ("Cómo usarlo", definicion["uso"]),
        ("Licencia", " · ".join(meta["pie"][1:])),
    ):
        hoja.cell(fila, 1, etiqueta).font = negrita
        celda = hoja.cell(fila, 2, texto)
        celda.font, celda.alignment = normal, ajuste
        fila += 1
    fila += 1
    hoja.cell(fila, 1, "Columna").font = negrita
    hoja.cell(fila, 2, "Qué registrar").font = negrita
    for col in (1, 2):
        hoja.cell(fila, col).fill = PatternFill("solid", fgColor=tinte)
    for nombre, descripcion, _opciones in definicion["columnas"]:
        fila += 1
        hoja.cell(fila, 1, nombre).font = negrita
        celda = hoja.cell(fila, 2, descripcion)
        celda.font, celda.alignment = normal, ajuste
        for col in (1, 2):
            hoja.cell(fila, col).border = borde

    datos = libro.create_sheet("Registro")
    datos.freeze_panes = "A2"
    for i, (nombre, descripcion, opciones) in enumerate(definicion["columnas"], start=1):
        celda = datos.cell(1, i, nombre)
        celda.font = Font(name="Inter", size=10, bold=True, color=c["brand-white"])
        celda.fill = PatternFill("solid", fgColor=morado)
        celda.alignment = Alignment(wrap_text=True, vertical="center")
        letra = get_column_letter(i)
        datos.column_dimensions[letra].width = max(16, min(40, len(nombre) + 6))
        rango = f"{letra}2:{letra}{FILAS_CON_FORMATO + 1}"
        if opciones:
            validacion = DataValidation(
                type="list", formula1='"' + ",".join(opciones) + '"', allow_blank=True
            )
            validacion.error = "Elige un valor de la lista."
            validacion.prompt = descripcion
            datos.add_data_validation(validacion)
            validacion.add(rango)
    datos.row_dimensions[1].height = 32
    datos.auto_filter.ref = f"A1:{get_column_letter(len(definicion['columnas']))}1"

    libro.properties.title = f"{meta['codigo']} · {meta['titulo']}"
    libro.properties.creator = "BLANDSKRON SpA"
    libro.properties.subject = "BEAIF · BLANDSKRON Enterprise AI Framework"
    ruta.parent.mkdir(parents=True, exist_ok=True)
    libro.save(ruta)
