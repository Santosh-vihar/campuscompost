# main.py
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlmodel import Field, SQLModel, create_engine, Session, select
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, EmailStr
import uuid
import os
import shutil
import hashlib
import json
from dotenv import load_dotenv
from urllib.parse import quote

load_dotenv()

# Google Cloud SQL Configuration
# Change these to your actual values or use environment variables
CLOUD_HOST = os.getenv("DB_HOST", "34.14.201.179")  # Replace with your Public IP
CLOUD_USER = os.getenv("DB_USER", "campususer")
CLOUD_PASSWORD = os.getenv("DB_PASSWORD", "V!h@r007")
CLOUD_DATABASE = os.getenv("DB_NAME", "campuscompost")

# Use SQLite for local development, Cloud SQL for production
USE_CLOUD = os.getenv("USE_CLOUD", "False").lower() == "true"

if USE_CLOUD:
    # Google Cloud SQL connection with URL-encoded password
    encoded_password = quote(CLOUD_PASSWORD, safe='')
    DATABASE_URL = f"mysql+pymysql://{CLOUD_USER}:{encoded_password}@{CLOUD_HOST}/{CLOUD_DATABASE}"
else:
    # Local SQLite database
    DATABASE_URL = "sqlite:///./campuscompost.db"

engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args={"check_same_thread": False} if not USE_CLOUD else {}
)


app = FastAPI(title="CampusCompost API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files
if os.path.exists("./static"):
    app.mount("/static", StaticFiles(directory="./static"), name="static")

UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ============= HTML File Routes =============
@app.get("/", include_in_schema=False)
async def root():
    """Serve login page at root"""
    return FileResponse("login.html", media_type="text/html")

@app.get("/login", include_in_schema=False)
async def login_page():
    """Serve login page"""
    return FileResponse("login.html", media_type="text/html")

@app.get("/buyer", include_in_schema=False)
async def buyer_page():
    """Serve buyer dashboard"""
    return FileResponse("buyer.html", media_type="text/html")

@app.get("/seller", include_in_schema=False)
async def seller_page():
    """Serve seller dashboard"""
    return FileResponse("seller.html", media_type="text/html")

def hash_password(password: str) -> str:
    """Hash a password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against its hash"""
    return hash_password(password) == hashed

class RequestStatus:
    OPEN = "open"
    ACCEPTED = "accepted"
    COMPLETED = "completed"

class PickupRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    uuid: str = Field(default_factory=lambda: str(uuid.uuid4()), index=True)
    title: str
    location: str
    lat: Optional[float] = None
    lng: Optional[float] = None
    weight_kg: float
    waste_type: str  # cooked / uncooked / wet / dry
    photo_path: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    status: str = Field(default=RequestStatus.OPEN)
    seller_id: Optional[int] = None
    buyer_id: Optional[int] = None

class Buyer(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = Field(unique=True, index=True)
    password: str
    contact: str
    location: str
    lat: Optional[float] = None
    lng: Optional[float] = None
    user_type: str = "buyer"
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Seller(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = Field(unique=True, index=True)
    password: str
    contact: str
    company_name: str
    location: str
    lat: Optional[float] = None
    lng: Optional[float] = None
    user_type: str = "seller"
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AcceptRequestBody(BaseModel):
    buyer_id: int

class BuyerResponse(BaseModel):
    id: int
    name: str
    contact: str
    location: str
    lat: Optional[float]
    lng: Optional[float]

class LoginRequest(BaseModel):
    email: str
    password: str

class SignupRequest(BaseModel):
    name: str
    email: str
    password: str
    contact: str
    location: str
    user_type: str  # "buyer" or "seller"
    company_name: Optional[str] = None

class LoginResponse(BaseModel):
    success: bool
    user_id: int
    user_type: str
    name: str
    email: str
    message: str

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    # Seed sample data if none exists
    with Session(engine) as session:
        buyers = session.exec(select(Buyer)).all()
        if not buyers:
            sample_buyers = [
                Buyer(
                    name="Farmer John",
                    email="farmer1@example.com",
                    password=hash_password("123456"),
                    contact="9999999990",
                    location="North Campus",
                    lat=0.0,
                    lng=0.0
                ),
                Buyer(
                    name="Local Farmer A",
                    email="farmer2@example.com",
                    password=hash_password("123456"),
                    contact="9999999991",
                    location="East Gate",
                    lat=0.0,
                    lng=0.0
                ),
                Buyer(
                    name="Compost Center",
                    email="compost@example.com",
                    password=hash_password("123456"),
                    contact="9999999992",
                    location="South Block",
                    lat=0.0,
                    lng=0.0
                ),
            ]
            session.add_all(sample_buyers)
            session.commit()

@app.post("/requests", response_model=PickupRequest)
async def create_request(
    title: str = Form(...),
    location: str = Form(...),
    weight_kg: float = Form(...),
    waste_type: str = Form("cooked"),
    lat: Optional[float] = Form(None),
    lng: Optional[float] = Form(None),
    seller_id: int = Form(...),
    photo: Optional[UploadFile] = File(None),
):
    photo_path = None
    if photo:
        ext = os.path.splitext(photo.filename)[1]
        fname = f"{uuid.uuid4().hex}{ext}"
        path = os.path.join(UPLOAD_DIR, fname)
        with open(path, "wb") as buffer:
            shutil.copyfileobj(photo.file, buffer)
        photo_path = path

    req = PickupRequest(
        title=title,
        location=location,
        weight_kg=weight_kg,
        waste_type=waste_type,
        lat=lat,
        lng=lng,
        photo_path=photo_path,
        seller_id=seller_id,
    )
    with Session(engine) as session:
        session.add(req)
        session.commit()
        session.refresh(req)
    return req

@app.get("/requests", response_model=List[PickupRequest])
def list_requests(status: Optional[str] = None):
    with Session(engine) as session:
        q = select(PickupRequest)
        if status:
            q = q.where(PickupRequest.status == status)
        return session.exec(q.order_by(PickupRequest.created_at.desc())).all()

@app.get("/buyers", response_model=List[Buyer])
def get_buyers():
    with Session(engine) as session:
        return session.exec(select(Buyer)).all()

@app.get("/stats")
def stats():
    with Session(engine) as session:
        total_offered = session.exec(select(PickupRequest)).all()
        total_waste = sum(r.weight_kg for r in total_offered)
        accepted = session.exec(select(PickupRequest).where(PickupRequest.status == RequestStatus.ACCEPTED)).all()
        completed = session.exec(select(PickupRequest).where(PickupRequest.status == RequestStatus.COMPLETED)).all()
    return {
        "total_requests": len(total_offered),
        "total_waste_kg": total_waste,
        "accepted": len(accepted),
        "completed": len(completed),
    }

@app.get("/requests/buyer/{buyer_id}")
def get_requests_for_buyer(buyer_id: int):
    with Session(engine) as session:
        requests = session.exec(
            select(PickupRequest).where(PickupRequest.buyer_id == buyer_id)
        ).all()
    return requests

@app.post("/requests/{req_id}/accept")
def accept_request(req_id: int, body: AcceptRequestBody):
    with Session(engine) as session:
        req = session.get(PickupRequest, req_id)
        if not req:
            raise HTTPException(404, "Request not found")
        if req.status != RequestStatus.OPEN:
            raise HTTPException(400, "Request not open")
        buyer = session.get(Buyer, body.buyer_id)
        if not buyer:
            raise HTTPException(404, "Buyer not found")
        req.status = RequestStatus.ACCEPTED
        req.buyer_id = body.buyer_id
        session.add(req)
        session.commit()
        session.refresh(req)
    return {"ok": True, "request": req}

@app.post("/requests/{req_id}/complete")
def complete_request(req_id: int):
    with Session(engine) as session:
        req = session.get(PickupRequest, req_id)
        if not req:
            raise HTTPException(404, "Request not found")
        req.status = RequestStatus.COMPLETED
        session.add(req)
        session.commit()
        session.refresh(req)
    return {"ok": True, "request": req}

@app.post("/requests/{req_id}/cancel")
def cancel_request(req_id: int):
    """Cancel an accepted request (goes back to OPEN for buyers to accept)"""
    with Session(engine) as session:
        req = session.get(PickupRequest, req_id)
        if not req:
            raise HTTPException(404, "Request not found")
        if req.status not in [RequestStatus.ACCEPTED]:
            raise HTTPException(400, "Can only cancel accepted requests")
        req.status = RequestStatus.OPEN
        req.buyer_id = None
        session.add(req)
        session.commit()
        session.refresh(req)
    return {"ok": True, "request": req, "message": "Order cancelled successfully"}

@app.delete("/requests/{req_id}")
def delete_request(req_id: int):
    """Delete a pickup request (only if OPEN status)"""
    with Session(engine) as session:
        req = session.get(PickupRequest, req_id)
        if not req:
            raise HTTPException(404, "Request not found")
        if req.status != RequestStatus.OPEN:
            raise HTTPException(400, "Can only delete open requests")
        session.delete(req)
        session.commit()
    return {"ok": True, "message": "Request deleted successfully"}

# ============= Authentication Endpoints =============

@app.post("/auth/signup", response_model=LoginResponse)
def signup(request: SignupRequest):
    """Register a new user (buyer or seller)"""
    with Session(engine) as session:
        if request.user_type == "buyer":
            # Check if buyer already exists
            existing = session.exec(
                select(Buyer).where(Buyer.email == request.email)
            ).first()
            if existing:
                raise HTTPException(400, "Email already registered")
            
            buyer = Buyer(
                name=request.name,
                email=request.email,
                password=hash_password(request.password),
                contact=request.contact,
                location=request.location,
            )
            session.add(buyer)
            session.commit()
            session.refresh(buyer)
            
            return LoginResponse(
                success=True,
                user_id=buyer.id,
                user_type="buyer",
                name=buyer.name,
                email=buyer.email,
                message="Buyer account created successfully"
            )
        
        elif request.user_type == "seller":
            # Check if seller already exists
            existing = session.exec(
                select(Seller).where(Seller.email == request.email)
            ).first()
            if existing:
                raise HTTPException(400, "Email already registered")
            
            seller = Seller(
                name=request.name,
                email=request.email,
                password=hash_password(request.password),
                contact=request.contact,
                company_name=request.company_name or request.name,
                location=request.location,
            )
            session.add(seller)
            session.commit()
            session.refresh(seller)
            
            return LoginResponse(
                success=True,
                user_id=seller.id,
                user_type="seller",
                name=seller.name,
                email=seller.email,
                message="Seller account created successfully"
            )

@app.post("/auth/login", response_model=LoginResponse)
def login(request: LoginRequest):
    """Login user (buyer or seller)"""
    with Session(engine) as session:
        # Try buyer login
        buyer = session.exec(
            select(Buyer).where(Buyer.email == request.email)
        ).first()
        
        if buyer and verify_password(request.password, buyer.password):
            return LoginResponse(
                success=True,
                user_id=buyer.id,
                user_type="buyer",
                name=buyer.name,
                email=buyer.email,
                message="Login successful"
            )
        
        # Try seller login
        seller = session.exec(
            select(Seller).where(Seller.email == request.email)
        ).first()
        
        if seller and verify_password(request.password, seller.password):
            return LoginResponse(
                success=True,
                user_id=seller.id,
                user_type="seller",
                name=seller.name,
                email=seller.email,
                message="Login successful"
            )
        
        raise HTTPException(401, "Invalid email or password")
