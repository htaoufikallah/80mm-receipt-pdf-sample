from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


PAGE_WIDTH_MM = 80
PRINTABLE_WIDTH_MM = 72
LEFT_MARGIN_MM = 4
RIGHT_MARGIN_MM = 4
TOP_MARGIN_MM = 5
BOTTOM_MARGIN_MM = 6

PAGE_WIDTH = PAGE_WIDTH_MM * mm
PRINTABLE_WIDTH = PRINTABLE_WIDTH_MM * mm
LEFT_MARGIN = LEFT_MARGIN_MM * mm
RIGHT_MARGIN = RIGHT_MARGIN_MM * mm
TOP_MARGIN = TOP_MARGIN_MM * mm
BOTTOM_MARGIN = BOTTOM_MARGIN_MM * mm


def draw_centered_text(pdf, y, text, font_name="Helvetica", font_size=9):
    pdf.setFont(font_name, font_size)
    text_width = stringWidth(text, font_name, font_size)
    x = (PAGE_WIDTH - text_width) / 2
    pdf.drawString(x, y, text)


def draw_rule(pdf, y, label=None):
    pdf.setStrokeColor(colors.black)
    pdf.setLineWidth(0.8)
    pdf.line(LEFT_MARGIN, y, PAGE_WIDTH - RIGHT_MARGIN, y)
    if label:
        pdf.setFont("Helvetica", 7)
        pdf.drawString(LEFT_MARGIN, y + 2, label)


def draw_key_value(pdf, y, key, value, font_size=9):
    pdf.setFont("Helvetica-Bold", font_size)
    pdf.drawString(LEFT_MARGIN, y, key)
    pdf.setFont("Helvetica", font_size)
    pdf.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, y, value)


def draw_width_markers(pdf, y):
    pdf.setFont("Helvetica", 7)
    pdf.drawString(LEFT_MARGIN, y, "Left margin: 4mm")
    pdf.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, y, "Right margin: 4mm")
    y -= 10

    pdf.setLineWidth(0.8)
    pdf.line(LEFT_MARGIN, y, PAGE_WIDTH - RIGHT_MARGIN, y)
    pdf.line(LEFT_MARGIN, y - 10, LEFT_MARGIN, y + 10)
    pdf.line(PAGE_WIDTH - RIGHT_MARGIN, y - 10, PAGE_WIDTH - RIGHT_MARGIN, y + 10)
    pdf.drawCentredString(PAGE_WIDTH / 2, y + 4, "72mm printable width")
    return y - 16


def draw_black_bars(pdf, y):
    pdf.setFont("Helvetica-Bold", 8)
    pdf.drawString(LEFT_MARGIN, y, "Density test")
    y -= 10

    bar_widths_mm = [72, 54, 36, 18]
    for width_mm in bar_widths_mm:
        width = width_mm * mm
        pdf.setFillColor(colors.black)
        pdf.rect(LEFT_MARGIN, y - 8, width, 8, fill=1, stroke=0)
        pdf.setFillColor(colors.black)
        pdf.setFont("Helvetica", 7)
        pdf.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, y - 6, f"{width_mm}mm")
        y -= 14

    return y


def draw_font_samples(pdf, y):
    pdf.setFont("Helvetica-Bold", 8)
    pdf.drawString(LEFT_MARGIN, y, "Font size test")
    y -= 12

    for size in [8, 9, 10, 12, 14]:
        pdf.setFont("Helvetica", size)
        pdf.drawString(LEFT_MARGIN, y, f"{size}pt: The quick brown fox 1234567890")
        y -= size + 3

    return y


def draw_alignment_samples(pdf, y):
    pdf.setFont("Helvetica-Bold", 8)
    pdf.drawString(LEFT_MARGIN, y, "Alignment test")
    y -= 12

    pdf.setFont("Helvetica", 9)
    pdf.drawString(LEFT_MARGIN, y, "LEFT")
    pdf.drawCentredString(PAGE_WIDTH / 2, y, "CENTER")
    pdf.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, y, "RIGHT")
    return y - 14


def draw_item_table(pdf, y):
    item_x = LEFT_MARGIN
    qty_x = LEFT_MARGIN + (38 * mm)
    price_x = PAGE_WIDTH - RIGHT_MARGIN

    pdf.setFont("Helvetica-Bold", 8)
    pdf.drawString(item_x, y, "Item")
    pdf.drawString(qty_x, y, "Qty")
    pdf.drawRightString(price_x, y, "Amount")
    y -= 4
    draw_rule(pdf, y)
    y -= 12

    rows = [
        ("Wireless Mouse", "1", "$25.00"),
        ("Mechanical Keyboard", "1", "$75.00"),
        ("USB-C Cable 2m", "2", "$16.00"),
        ("Thermal Paper Roll", "3", "$10.50"),
    ]

    pdf.setFont("Helvetica", 9)
    for item, qty, amount in rows:
        pdf.drawString(item_x, y, item)
        pdf.drawString(qty_x, y, qty)
        pdf.drawRightString(price_x, y, amount)
        y -= 13

    draw_rule(pdf, y + 4)
    y -= 6
    draw_key_value(pdf, y, "TOTAL", "$126.50", font_size=10)
    return y - 16


def build_receipt(filename="rongta_rp336_test_receipt.pdf"):
    page_height_mm = 240
    page_height = page_height_mm * mm
    pdf = canvas.Canvas(filename, pagesize=(PAGE_WIDTH, page_height))
    pdf.setTitle("Rongta RP336 Test Receipt")
    pdf.setAuthor("GitHub Copilot")
    pdf.setSubject("80mm thermal receipt printer alignment and print test")

    y = page_height - TOP_MARGIN

    draw_centered_text(pdf, y, "RONGTA RP336 TEST RECEIPT", "Helvetica-Bold", 13)
    y -= 14
    draw_centered_text(pdf, y, "80mm paper | 72mm printable area | 203 DPI target", "Helvetica", 8)
    y -= 18

    draw_key_value(pdf, y, "Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    y -= 12
    draw_key_value(pdf, y, "Paper width", "80mm")
    y -= 12
    draw_key_value(pdf, y, "Printable width", "72mm")
    y -= 14

    draw_rule(pdf, y, "Top rule")
    y -= 18
    y = draw_width_markers(pdf, y)
    y -= 4
    y = draw_alignment_samples(pdf, y)
    y -= 4
    y = draw_font_samples(pdf, y)
    y -= 2
    y = draw_black_bars(pdf, y)
    y -= 4
    y = draw_item_table(pdf, y)

    draw_rule(pdf, y, "Cut here")
    y -= 16
    draw_centered_text(pdf, y, "Thank you for testing thermal output.", "Helvetica", 8)
    y -= 10
    draw_centered_text(pdf, y, "If text is clipped, disable print scaling in the driver.", "Helvetica", 8)
    y -= 10
    draw_centered_text(pdf, y, "Expected output: sharp text, full-width bars, aligned totals.", "Helvetica", 8)

    pdf.showPage()
    pdf.save()
    return filename


if __name__ == "__main__":
    output = build_receipt()
    print(f"Generated {output}")