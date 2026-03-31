from pydantic import BaseModel

class LeadInquiry(BaseModel):
    email: str
    company_name: str
    service_name: str
    description: str
    whatsapp: str