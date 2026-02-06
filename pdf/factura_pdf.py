import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generar_factura_pdf(factura, carpeta_facturas="facturas"):
    os.makedirs(carpeta_facturas, exist_ok=True)

    nombre_archivo = f"{factura['numero']}.pdf"
    ruta = os.path.join(carpeta_facturas, nombre_archivo)

    c = canvas.Canvas(ruta, pagesize=A4)
    ancho, alto = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, alto - 50, "FACTURA - TALLER DE MOTOS")

    c.setFont("Helvetica", 11)
    c.drawString(50, alto - 90, f"N° Factura: {factura['numero']}")
    c.drawString(50, alto - 110, f"Fecha: {factura['fecha']}")

    c.drawString(
        50, alto - 140,
        f"Cliente: {factura['cliente_id']} - {factura['cliente_nombre']}"
    )

    c.drawString(
        50, alto - 160,
        f"Servicio: {factura['servicio_id']} - {factura['servicio_nombre']}"
    )

    c.drawString(50, alto - 190, f"Subtotal: ${factura['subtotal']:.2f}")
    c.drawString(50, alto - 210, f"IVA: ${factura['iva']:.2f}")
    c.drawString(50, alto - 230, f"Total: ${factura['total']:.2f}")
    c.drawString(50, alto - 260, f"Método de pago: {factura['metodo_pago']}")

    c.save()

    return os.path.abspath(ruta)
