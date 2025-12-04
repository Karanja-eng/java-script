from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from datetime import datetime
import os

def generate_invoice(client, items):
    file_path = f'invoices/invoice_{client.id}_{int(datetime.now().timestamp())}.pdf'
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    c = canvas.Canvas(file_path, pagesize=A4)
    
    # Header
    c.setFont('Helvetica-Bold', 16)
    c.drawString(50, 800, 'Construction Co.')
    c.setFont('Helvetica', 12)
    c.drawString(50, 780, '123 Builder Street, City, Country')
    c.drawString(50, 760, 'Invoice')
    
    # Client Info
    c.drawString(400, 800, f'Invoice No: INV-{client.id}')
    c.drawString(400, 780, f'Date: {datetime.now().strftime("%Y-%m-%d")}')
    c.drawString(50, 720, f'To: {client.name}')
    c.drawString(50, 700, client.address)
    
    # Items Table
    data = [['Description', 'Quantity', 'Unit Price', 'Total']]
    for item in items:
        total = item['quantity'] * item['unitPrice']
        data.append([item['description'], item['quantity'], f'${item["unitPrice"]:.2f}', f'${total:.2f}'])
    
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    table.wrapOn(c, 500, 400)
    table.drawOn(c, 50, 600)
    
    # Total
    total = sum(item['quantity'] * item['unitPrice'] for item in items)
    c.drawString(400, 550, f'Total: ${total:.2f}')
    
    c.save()
    return file_path

def generate_quotation(client, items):
    file_path = f'quotations/quotation_{client.id}_{int(datetime.now().timestamp())}.pdf'
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    c = canvas.Canvas(file_path, pagesize=A4)
    
    # Header
    c.setFont('Helvetica-Bold', 16)
    c.drawString(50, 800, 'Construction Co.')
    c.setFont('Helvetica', 12)
    c.drawString(50, 780, '123 Builder Street, City, Country')
    c.drawString(50, 760, 'Quotation')
    
    # Client Info
    c.drawString(400, 800, f'Quote No: Q-{client.id}')
    c.drawString(400, 780, f'Date: {datetime.now().strftime("%Y-%m-%d")}')
    c.drawString(50, 720, f'To: {client.name}')
    c.drawString(50, 700, client.address)
    
    # Items Table
    data = [['Description', 'Quantity', 'Unit Price', 'Total']]
    for item in items:
        total = item['quantity'] * item['unitPrice']
        data.append([item['description'], item['quantity'], f'${item["unitPrice"]:.2f}', f'${total:.2f}'])
    
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    table.wrapOn(c, 500, 400)
    table.drawOn(c, 50, 600)
    
    # Total
    total = sum(item['quantity'] * item['unitPrice'] for item in items)
    c.drawString(400, 550, f'Estimated Total: ${total:.2f}')
    
    c.save()
    return file_path

def generate_taking_off(client, items):
    file_path = f'taking_off/taking_off_{client.id}_{int(datetime.now().timestamp())}.pdf'
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    c = canvas.Canvas(file_path, pagesize=A4)
    
    # Header (British Standard Taking Off Sheet)
    c.setFont('Helvetica-Bold', 16)
    c.drawString(50, 800, 'Construction Co.')
    c.setFont('Helvetica', 12)
    c.drawString(50, 780, 'Taking Off Sheet')
    c.drawString(50, 760, f'Project: {client.project_name}')
    c.drawString(400, 780, f'Date: {datetime.now().strftime("%Y-%m-%d")}')
    
    # Taking Off Table
    data = [['Item No', 'Description', 'Unit', 'Quantity', 'Rate', 'Total']]
    for i, item in enumerate(items, 1):
        total = item['quantity'] * item['unitPrice']
        data.append([str(i), item['description'], 'No', item['quantity'], f'${item["unitPrice"]:.2f}', f'${total:.2f}'])
    
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    table.wrapOn(c, 500, 400)
    table.drawOn(c, 50, 600)
    
    c.save()
    return file_path