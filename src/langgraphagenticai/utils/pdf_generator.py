from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO
import textwrap

def generate_pdf(title: str, content: str) -> BytesIO:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4
    y = height - 50

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, y, title)
    y -= 30

    pdf.setFont("Helvetica", 11)

    for line in content.split("\n"):
        wrapped = textwrap.wrap(line, 90)
        if not wrapped:
            y -= 15
        for w in wrapped:
            if y < 50:
                pdf.showPage()
                pdf.setFont("Helvetica", 11)
                y = height - 50
            pdf.drawString(50, y, w)
            y -= 15

    pdf.save()
    buffer.seek(0)
    return buffer
