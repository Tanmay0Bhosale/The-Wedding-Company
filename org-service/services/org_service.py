from app.database import org_collection, admin_collection, db
from utils.password import hash_password

async def create_organization(data):
    existing = await org_collection.find_one(
        {"organization_name": data.organization_name}
    )
    if existing:
        return None

    collection_name = f"org_{data.organization_name}"

    admin = {
        "email": data.email,
        "password_hash": hash_password(data.password),
        "organization_name": data.organization_name
    }

    admin_result = await admin_collection.insert_one(admin)

    org = {
    "organization_name": data.organization_name,
    "collection_name": collection_name,
    "admin_id": str(admin_result.inserted_id)  # ✅ convert ObjectId to string
}



    await org_collection.insert_one(org)
    await db[collection_name].insert_one({"init": True})

    return org
