from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import leads

app = FastAPI(title="Ixiera Backend API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(leads.router, prefix="/api/leads", tags=["Leads"])

@app.get("/")
def read_root():
    return {"status": "Mesin API Ixiera udah jalan bos!"}