import pytesseract
from PIL import Image
import re
from openpyxl import load_workbook
import os
import uuid
from datetime import datetime

def extract_single_receipt(image_path):
    text = pytesseract.image_to_string(Image.open(image_path))
    data = {}

    data["supplier"] = re.search(r"(?i)supplier[:\-]?\s*([A-Z\s]+)", text).group(1).strip() if re.search(r"(?i)supplier[:\-]?\s*([A-Z\s]+)", text) else "UNKNOWN"
    data["kra_pin"] = re.search(r"(P\d{9}[A-Z])", text).group(1) if re.search(r"(P\d{9}[A-Z])", text) else "UNKNOWN"
    data["vat"] = float(re.search(r"(?i)VAT[:\-]?\s*(\d+(\.\d+)?)", text).group(1)) if re.search(r"(?i)VAT[:\-]?\s*(\d+(\.\d+)?)", text) else 0.0
    data["total"] = float(re.search(r"(?i)total[:\-]?\s*(\d+(\.\d+)?)", text).group(1)) if re.search(r"(?i)total[:\-]?\s*(\d+(\.\d+)?)", text) else 0.0
    data["date"] = datetime.today().strftime("%d-%m-%Y")

    return data

def fill_vat_excel_multiple(rows):
    template_path = "templates/VAT3_TEMPLATE.xlsm"
    output_path = f"output/vat3_return_{uuid.uuid4().hex}.xlsm"

    wb = load_workbook(template_path, keep_vba=True)
    sheet = wb.active

    start_row = 5
    for i, row in enumerate(rows):
        r = start_row + i
        sheet[f"A{r}"] = row["supplier"]
        sheet[f"B{r}"] = row["kra_pin"]
        sheet[f"C{r}"] = row["date"]
        sheet[f"D{r}"] = row["total"]
        sheet[f"E{r}"] = row["vat"]

    wb.save(output_path)
    return output_path