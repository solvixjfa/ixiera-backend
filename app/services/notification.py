import os
import httpx

async def send_telegram_notif(company_name: str, service_name: str, whatsapp: str, email: str, description: str):
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    
    if not token or not chat_id:
        print("Peringatan: Kunci Telegram kosong, skip notifikasi.")
        return

    text = f"""🚨 <b>INQUIRY BARU IXIERA!</b> 🚨\n\n🏢 <b>Perusahaan:</b> {company_name}\n🎯 <b>Layanan:</b> {service_name}\n📱 <b>WhatsApp:</b> {whatsapp}\n📧 <b>Email:</b> {email}\n💬 <b>Kebutuhan:</b>\n<i>{description}</i>"""
    
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
    
    async with httpx.AsyncClient() as client:
        try:
            await client.post(url, json=payload)
        except Exception as e:
            print(f"Gagal ngirim Telegram: {e}")