"""Genera paper/articulo.docx a partir de paper/articulo.md.

Formato: artículo científico estándar (IMRyD, APA 7): A4, márgenes de 2,5 cm,
Times New Roman 12, interlineado 1,5, texto justificado, tablas y figuras con
número en negrita y título en cursiva encima, referencias con sangría francesa.

Requiere pandoc y python-docx.
Uso: python paper/build_docx.py
"""
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
FONT = "Times New Roman"
BLACK = RGBColor(0, 0, 0)


def set_font(style, size=12, bold=None, italic=None):
    style.font.name = FONT
    style.font.size = Pt(size)
    style.font.color.rgb = BLACK
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    rpr = style.element.get_or_add_rPr()
    fonts = rpr.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts")
    if fonts is None:
        fonts = rpr.makeelement("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts", {})
        rpr.append(fonts)
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    for attr in ("asciiTheme", "hAnsiTheme", "cstheme", "eastAsiaTheme"):
        fonts.attrib.pop(f"{w}{attr}", None)
    for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
        fonts.set(f"{w}{attr}", FONT)


def para(style, align=None, before=0, after=6, spacing=1.5, first_indent=None, left=None):
    pf = style.paragraph_format
    if align is not None:
        pf.alignment = align
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = spacing
    if first_indent is not None:
        pf.first_line_indent = first_indent
    if left is not None:
        pf.left_indent = left


def find_style(doc, name):
    # Se busca por nombre visible: python-docx traduce "Heading 1" a "heading 1",
    # pero la plantilla de pandoc lo guarda como "Heading 1".
    for st in doc.styles:
        if st.name == name:
            return st
    return None


def get_style(doc, name, base="Normal"):
    st = find_style(doc, name)
    if st is None:
        st = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = find_style(doc, base)
    return st


def build_reference(path):
    default = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"],
                             capture_output=True, check=True).stdout
    path.write_bytes(default)
    doc = Document(path)
    for s in doc.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21.0)
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(2.5)

    J, C, L = WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT
    for name in ("Normal", "Body Text", "First Paragraph"):
        st = get_style(doc, name)
        set_font(st)
        para(st, J)
    st = get_style(doc, "Compact")  # texto dentro de las tablas
    set_font(st, 10)
    para(st, L, after=0, spacing=1.0)
    for name, size, before in (("Heading 1", 12, 12), ("Heading 2", 12, 10), ("Heading 3", 12, 8)):
        st = get_style(doc, name)
        set_font(st, size, bold=True, italic=(name == "Heading 3"))
        para(st, L, before=before, after=6)
    st = get_style(doc, "Title")
    set_font(st, 14, bold=True)
    para(st, C, after=8, spacing=1.15)
    st = get_style(doc, "Subtitle")
    set_font(st, 12, bold=False, italic=True)
    para(st, C, after=12, spacing=1.15)
    st = get_style(doc, "Autores")
    set_font(st, 12, bold=True)
    para(st, C, after=4, spacing=1.15)
    st = get_style(doc, "Afiliacion")
    set_font(st, 10)
    para(st, C, after=14, spacing=1.15)
    st = get_style(doc, "Encabezado resumen")
    set_font(st, 12, bold=True)
    para(st, C, before=6, after=4, spacing=1.15)
    st = get_style(doc, "Resumen")
    set_font(st, 11)
    para(st, J, after=4, spacing=1.15, left=Cm(1))
    st.paragraph_format.right_indent = Cm(1)
    st = get_style(doc, "Palabras clave")
    set_font(st, 11)
    para(st, J, after=10, spacing=1.15, left=Cm(1))
    st.paragraph_format.right_indent = Cm(1)
    st = get_style(doc, "Caption")
    set_font(st, 11, italic=False)
    para(st, L, before=10, after=4, spacing=1.15)
    st.paragraph_format.keep_with_next = True
    st = get_style(doc, "Nota de tabla")
    set_font(st, 10)
    para(st, J, before=2, after=10, spacing=1.15)
    st = get_style(doc, "Referencia")
    set_font(st, 12)
    para(st, L, after=6, spacing=1.5, left=Cm(1.27), first_indent=Cm(-1.27))
    st = get_style(doc, "Block Text")
    set_font(st, 12)
    para(st, J)
    doc.save(path)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        ref = Path(tmp) / "reference.docx"
        build_reference(ref)
        subprocess.run(["pandoc", "articulo.md", "-o", "articulo.docx", f"--reference-doc={ref}",
                        "--resource-path=."], cwd=HERE, check=True)
    # Pandoc no aplica el estilo de párrafo a cada párrafo dentro de un div;
    # se asigna el estilo de referencias a todos los párrafos tras "Referencias".
    doc = Document(HERE / "articulo.docx")
    in_refs = False
    for p in doc.paragraphs:
        if p.style is not None and p.style.name.startswith("Heading") and p.text.strip() == "Referencias":
            in_refs = True
            continue
        if in_refs and p.text.strip():
            p.style = find_style(doc, "Referencia")
    # Tablas a todo el ancho de la página
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    for t in doc.tables:
        tblpr = t._tbl.tblPr
        tblw = tblpr.find(f"{w}tblW")
        if tblw is None:
            tblw = tblpr.makeelement(f"{w}tblW", {})
            tblpr.append(tblw)
        tblw.set(f"{w}type", "pct")
        tblw.set(f"{w}w", "5000")
    doc.save(HERE / "articulo.docx")
    print("ok:", HERE / "articulo.docx")


if __name__ == "__main__":
    main()
