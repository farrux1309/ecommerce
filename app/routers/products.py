import uuid
import shutil
from fastapi import APIRouter, UploadFile, File, Depends
from app.dependencies.auth import RoleChecker

router = APIRouter()

@router.post("/")
async def create_product(
    title: str,
    file: UploadFile = File(...),
    user=Depends(RoleChecker(["seller", "admin"]))
):
    # Faylni saqlash
    file_ext = file.filename.split(".")[-1]
    filename = f"{uuid.uuid4()}.{file_ext}"
    path = f"uploads/{filename}"
    
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # DB ga saqlash logikasi...
    return {"message": "Mahsulot yaratildi", "image": path}