import pandas as pd
from openpyxl import load_workbook
import uuid

def parse_p9(file_path):
    df = pd.read_excel(file_path)
    # Placeholder: extract necessary fields for income return
    # Customize depending on actual P9 format
    salary = df.get("Basic Salary", [0]).sum()
    tax_paid = df.get("PAYE", [0]).sum()
    benefits = df.get("Benefits", [0]).sum()
    return {
        "salary": salary,
        "benefits": benefits,
        "tax_paid": tax_paid
    }

def fill_individual_return(data):
    template_path = "templates/INDIVIDUAL_INCOME_RETURN.xlsm"
    output_path = f"output/individual_return_{uuid.uuid4().hex}.xlsm"

    wb = load_workbook(template_path, keep_vba=True)
    ws = wb.active
    ws["B5"] = data["salary"]
    ws["B6"] = data["benefits"]
    ws["B7"] = data["tax_paid"]

    wb.save(output_path)
    return output_path
