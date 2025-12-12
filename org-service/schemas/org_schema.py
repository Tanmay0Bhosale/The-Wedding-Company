from pydantic import BaseModel, EmailStr

class CreateOrg(BaseModel):
    organization_name: str
    email: EmailStr
    password: str
