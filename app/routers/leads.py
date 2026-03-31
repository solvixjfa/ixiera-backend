import os
from fastapi import APIRouter, BackgroundTasks, HTTPException
from supabase import create_client, Client
from app.schemas.lead import LeadInquiry
from app.services.notification import send_telegram_notif

router = APIRouter()

@router.post("/")
async def submit_lead(lead: LeadInquiry, background_tasks: BackgroundTasks):
    try:
        supabase_url = os.environ.get("SUPABASE_URL")
        supabase_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
        
        # Bypass kalau lagi ngetes di lokal tanpa kunci rahasia
        if not supabase_url or not supabase_key:
            background_tasks.add_task(send_telegram_notif, **lead.model_dump())
            return {"success": True, "message": "Sukses testing lokal (No DB)"}
            
        supabase: Client = create_client(supabase_url, supabase_key)
        
        data = {
            "email": lead.email,
            "company_name": lead.company_name,
            "service_name": lead.service_name,
            "description": lead.description,
            "whatsapp": lead.whatsapp,
            "status": "new"
        }
        
        # Simpan ke Supabase (Otomatis tembus RLS)
        supabase.table("inquiries").insert(data).execute()
        
        # Suruh ngirim Telegram di latar belakang
        background_tasks.add_task(send_telegram_notif, **lead.model_dump())
        
        return {"success": True, "message": "Data berhasil masuk"}

    except Exception as e:
        print(f"Error Backend: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))