from pydantic import BaseModel, EmailStr

class Admin(BaseModel):
    email: EmailStr
    password_hash: str
    organization_name: str
