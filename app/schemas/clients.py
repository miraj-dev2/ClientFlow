from pydantic import BaseModel, EmailStr
from enum import Enum
from datetime import date

class ClientStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    LEAD = "lead"

class ClientCreate(BaseModel):
    name: str
    company: str
    email: EmailStr
    phone: str 
    service: str
    status: ClientStatus = ClientStatus.ACTIVE

class ClientResponse(BaseModel):
    id : int
    name : str 
    company : str 
    email : EmailStr
    phone : str
    service : str
    status: ClientStatus
    date_joined : date

class ClientPatch(BaseModel):
    name : str | None = None
    company : str | None = None  
    email : EmailStr | None = None
    phone : str | None = None
    service : str | None = None
    status: ClientStatus | None = None 
