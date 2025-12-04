from fastapi import APIRouter, Request
from fastapi.responses import FileResponse
from services.paye_calc import compute_paye, generate_paye_excel

router = APIRouter()

@router.post("/compute_paye/")
async def compute(request: Request):
    data = await request.json()
    gross = data.get("gross", 0)
    return compute_paye(gross)

@router.post("/generate_paye/")
async def generate_all(request: Request):
    employees = await request.json()
    output = generate_paye_excel(employees)
    return FileResponse(output, filename="PAYE_Return.xlsx")
