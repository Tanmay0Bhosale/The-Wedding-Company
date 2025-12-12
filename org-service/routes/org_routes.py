from fastapi import APIRouter, HTTPException
from schemas.org_schema import CreateOrg
from services.org_service import create_organization
from app.database import org_collection
from bson import ObjectId

router = APIRouter(prefix="/org", tags=["Organization"])

@router.post("/create")
async def create_org(data: CreateOrg):
    org = await create_organization(data)
    if not org:
        raise HTTPException(status_code=400, detail="Organization already exists")

    return {
        "organization_name": org["organization_name"],
        "collection_name": org["collection_name"],
        "admin_id": org["admin_id"]
    }



@router.get("/get")
async def get_org(organization_name: str):
    org = await org_collection.find_one({"organization_name": organization_name})
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    # convert MongoDB ObjectId to string
    org["_id"] = str(org["_id"])

    return org
