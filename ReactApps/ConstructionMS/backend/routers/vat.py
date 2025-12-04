from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from typing import List
from utils.save_file import save_upload
from services.vat_filler import extract_single_receipt, fill_vat_excel_multiple

router = APIRouter()

@router.post("/preview_vat/")
async def preview_vat(files: List[UploadFile] = File(...)):
    all_data = []
    for file in files:
        path = save_upload(file)
        data = extract_single_receipt(path)
        all_data.append(data)
    return all_data

@router.post("/generate_vat/")
async def generate_vat(rows: List[dict]):
    path = fill_vat_excel_multiple(rows)
    return FileResponse(path, filename="VAT3_Return.xlsm")