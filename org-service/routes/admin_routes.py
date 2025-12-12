from fastapi import APIRouter, HTTPException
from schemas.admin_schema import AdminLogin
from services.auth_service import authenticate_admin

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/login")
async def admin_login(data: AdminLogin):
    token = await authenticate_admin(data.email, data.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": token}

