from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from utils.save_file import save_upload
from services.p9_parser import parse_p9, fill_individual_return

router = APIRouter()

@router.post("/parse_p9/")
async def parse(file: UploadFile = File(...)):
    path = save_upload(file)
    data = parse_p9(path)
    return data

@router.post("/generate_p9/")
async def generate(file: UploadFile = File(...)):
    path = save_upload(file)
    data = parse_p9(path)
    output_path = fill_individual_return(data)
    return FileResponse(output_path, filename="Income_Return.xlsm")
