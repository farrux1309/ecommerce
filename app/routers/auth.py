from fastapi import APIRouter, Depends, HTTPException, status
# Kerakli modellarni va schemalarni import qiling

router = APIRouter() # BU QATOR BO'LISHI SHART!

@router.post("/login")
async def login():
    # Login logikasi
    return {"message": "Success"}

@router.post("/register")
async def register():
    # Ro'yxatdan o'tish logikasi
    return {"message": "User created"}