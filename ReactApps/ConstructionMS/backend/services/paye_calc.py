import uuid
from openpyxl import load_workbook

def compute_paye(gross_salary):
    nssf = 200
    nhif = 500
    taxable = gross_salary - nssf
    paye = 0

    if taxable <= 24000:
        paye = taxable * 0.10
    elif taxable <= 32333:
        paye = 24000 * 0.10 + (taxable - 24000) * 0.25
    elif taxable <= 500000:
        paye = 24000 * 0.10 + 8333 * 0.25 + (taxable - 32333) * 0.30
    elif taxable <= 800000:
        paye = 24000 * 0.10 + 8333 * 0.25 + 467667 * 0.30 + (taxable - 500000) * 0.325
    else:
        paye = 24000 * 0.10 + 8333 * 0.25 + 467667 * 0.30 + 300000 * 0.325 + (taxable - 800000) * 0.35

    personal_relief = 2400
    net_paye = max(paye - personal_relief, 0)
    net_pay = gross_salary - net_paye - nhif - nssf

    return {
        "gross": gross_salary,
        "taxable": taxable,
        "nssf": nssf,
        "nhif": nhif,
        "paye": paye,
        "relief": personal_relief,
        "net_paye": net_paye,
        "net": net_pay
    }

def generate_paye_excel(employees):
    template_path = "templates/PAYE_RETURN_TEMPLATE.xlsx"
    output_path = f"output/paye_return_{uuid.uuid4().hex}.xlsx"
    wb = load_workbook(template_path)
    ws = wb.active

    for i, emp in enumerate(employees, start=2):
        res = compute_paye(emp["gross"])
        ws[f"A{i}"] = emp["name"]
        ws[f"B{i}"] = res["gross"]
        ws[f"C{i}"] = res["nssf"]
        ws[f"D{i}"] = res["nhif"]
        ws[f"E{i}"] = res["paye"]
        ws[f"F{i}"] = res["relief"]
        ws[f"G{i}"] = res["net_paye"]
        ws[f"H{i}"] = res["net"]

    wb.save(output_path)
    return output_path
