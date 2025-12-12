from app.database import admin_collection
from utils.password import verify_password
from utils.jwt import create_jwt

async def authenticate_admin(email: str, password: str):
    admin = await admin_collection.find_one({"email": email})
    if not admin:
        return None

    if not verify_password(password, admin["password_hash"]):
        return None

    return create_jwt({
        "admin_id": str(admin["_id"]),
        "organization_name": admin["organization_name"]
    })
