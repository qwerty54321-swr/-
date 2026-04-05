from pathlib import Path


def txt_to_pdf(txt_path: str, pdf_path: str) -> str:
    """Create a simple PDF from plain text using reportlab (if installed)."""
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
    except Exception as exc:  # pragma: no cover
        raise RuntimeError("Install reportlab to enable TXT->PDF") from exc

    txt = Path(txt_path).read_text(encoding="utf-8")
    c = canvas.Canvas(pdf_path, pagesize=A4)
    width, height = A4
    y = height - 40
    for line in txt.splitlines() or [""]:
        c.drawString(40, y, line[:120])
        y -= 16
        if y < 40:
            c.showPage()
            y = height - 40
    c.save()
    return pdf_path


def image_to_pdf(image_path: str, pdf_path: str) -> str:
    """Convert PNG/JPG to PDF with Pillow."""
    try:
        from PIL import Image
    except Exception as exc:  # pragma: no cover
        raise RuntimeError("Install pillow to enable image->PDF") from exc

    img = Image.open(image_path)
    rgb = img.convert("RGB")
    rgb.save(pdf_path, "PDF", resolution=100.0)
    return pdf_path
