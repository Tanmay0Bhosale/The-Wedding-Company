from fastapi import FastAPI
from routes.admin_routes import router as admin_router
from routes.org_routes import router as org_router

app = FastAPI(title="Organization Management Service")

app.include_router(admin_router)
app.include_router(org_router)
