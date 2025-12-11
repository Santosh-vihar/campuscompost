# System Architecture

## Application Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    CAMPUSCOMPOST SYSTEM                          │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                      FRONTEND (index.html)                       │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Navigation Bar & Branding                               │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Statistics Dashboard                                    │   │
│  │  ├─ Total Requests                                       │   │
│  │  ├─ Total Waste (kg)                                     │   │
│  │  ├─ Accepted Count                                       │   │
│  │  └─ Completed Count                                      │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Pickup Request Form                                     │   │
│  │  ├─ Title Input                                          │   │
│  │  ├─ Location Input                                       │   │
│  │  ├─ Weight (kg) Input                                    │   │
│  │  ├─ Waste Type Select                                    │   │
│  │  ├─ Photo Upload                                         │   │
│  │  └─ Photo Preview                                        │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Tabbed Request View                                     │   │
│  │  ├─ All Requests Tab                                     │   │
│  │  ├─ Open Requests Tab                                    │   │
│  │  ├─ Accepted Requests Tab                                │   │
│  │  └─ Completed Requests Tab                               │   │
│  │                                                           │   │
│  │  Request Card (per request):                             │   │
│  │  ├─ Title & Description                                  │   │
│  │  ├─ Location                                             │   │
│  │  ├─ Weight Badge                                         │   │
│  │  ├─ Waste Type Badge                                     │   │
│  │  ├─ Status Badge                                         │   │
│  │  ├─ Photo Thumbnail                                      │   │
│  │  ├─ Timestamp                                            │   │
│  │  └─ Action Button (Accept/Complete)                      │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Buyer Selection Modal                                   │   │
│  │  └─ Buyer List (Name, Contact, Location)                │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Toast Notifications                                     │   │
│  │  (Success/Error messages)                                │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  Technologies: HTML5, Bootstrap 5, JavaScript (Fetch API)        │
│  Auto-refresh: Every 10 seconds                                  │
└─────────────────────────────────────────────────────────────────┘
                              ↕
                    (HTTP REST API on :8000)
                              ↕
┌─────────────────────────────────────────────────────────────────┐
│                    BACKEND (main.py)                             │
│                    FastAPI Server                                │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │  API Endpoints                                          │    │
│  │                                                          │    │
│  │  POST   /requests                  Create new request   │    │
│  │  GET    /requests                  List all requests    │    │
│  │  GET    /requests?status={s}       Filter by status     │    │
│  │  GET    /requests/buyer/{id}       Requests for buyer   │    │
│  │  POST   /requests/{id}/accept      Accept a request     │    │
│  │  POST   /requests/{id}/complete    Complete request     │    │
│  │                                                          │    │
│  │  GET    /buyers                    Get all buyers       │    │
│  │  GET    /stats                     Get statistics       │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │  Data Models (SQLModel)                                 │    │
│  │                                                          │    │
│  │  PickupRequest:                                         │    │
│  │  ├─ id, uuid                                            │    │
│  │  ├─ title, location                                     │    │
│  │  ├─ lat, lng                                            │    │
│  │  ├─ weight_kg                                           │    │
│  │  ├─ waste_type                                          │    │
│  │  ├─ photo_path                                          │    │
│  │  ├─ created_at                                          │    │
│  │  ├─ status (open/accepted/completed)                    │    │
│  │  └─ buyer_id (foreign key)                              │    │
│  │                                                          │    │
│  │  Buyer:                                                 │    │
│  │  ├─ id                                                  │    │
│  │  ├─ name                                                │    │
│  │  ├─ contact                                             │    │
│  │  ├─ location                                            │    │
│  │  └─ lat, lng                                            │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
│  Features:                                                       │
│  ├─ CORS enabled                                                │
│  ├─ Automatic validation                                        │
│  ├─ File upload support (photos)                                │
│  ├─ Auto-commit to database                                     │
│  └─ Comprehensive error handling                                │
│                                                                   │
│  Technologies: FastAPI, SQLModel, SQLAlchemy                     │
└─────────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE (SQLite)                             │
│                   campuscompost.db                               │
│                                                                   │
│  Tables:                                                         │
│  ├─ pickup_request                                              │
│  │  ├─ id (PK)                                                  │
│  │  ├─ uuid (indexed)                                           │
│  │  ├─ title, location                                          │
│  │  ├─ lat, lng                                                 │
│  │  ├─ weight_kg, waste_type                                    │
│  │  ├─ photo_path                                               │
│  │  ├─ created_at                                               │
│  │  ├─ status                                                   │
│  │  └─ buyer_id (FK)                                            │
│  │                                                               │
│  └─ buyer                                                        │
│     ├─ id (PK)                                                  │
│     ├─ name, contact                                            │
│     ├─ location                                                 │
│     └─ lat, lng                                                 │
│                                                                   │
│  Auto-created on startup with sample buyers                      │
└─────────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────────┐
│                  FILE SYSTEM                                     │
│                                                                   │
│  ./uploads/           - User uploaded photos                     │
│  campuscompost.db     - SQLite database                          │
└─────────────────────────────────────────────────────────────────┘
```

## Request Lifecycle

```
User creates request
        ↓
    [Form Submit]
        ↓
Frontend validates form
        ↓
    [Fetch API POST]
        ↓
Backend validates data
        ↓
    [Save to Database]
        ↓
Create upload directory & file
        ↓
    [Response to Frontend]
        ↓
Display success notification
        ↓
Reset form & refresh data
        ↓
Update stats & display request
        ↓
    [Request in "Open" status]
        ↓
    [User clicks Accept]
        ↓
    [Show Buyer Modal]
        ↓
User selects buyer
        ↓
    [Fetch API POST to /accept]
        ↓
Backend updates request status
        ↓
    [Update buyer_id in database]
        ↓
Display success notification
        ↓
    [Request in "Accepted" status]
        ↓
    [User clicks Mark Complete]
        ↓
    [Confirmation dialog]
        ↓
User confirms
        ↓
    [Fetch API POST to /complete]
        ↓
Backend updates request status
        ↓
    [Request in "Completed" status]
        ↓
Remove action buttons
        ↓
Display in Completed tab
```

## Data Flow

```
User Interaction
    ↓
JavaScript Event Listener
    ↓
Form/Button Handler
    ↓
Data Preparation (FormData/JSON)
    ↓
Fetch API Call (with error handling)
    ↓
Backend Request Validation
    ↓
Database Transaction
    ↓
File Storage (if applicable)
    ↓
Response Generation
    ↓
Frontend Notification
    ↓
DOM Updates
    ↓
Auto-refresh triggered
    ↓
Data Display Updated
```

## Technology Relationship

```
Client Side:
    Bootstrap 5 (Styling)
    Font Awesome (Icons)
    Vanilla JavaScript (Logic)
    Fetch API (Communication)
           ↓
    HTTP REST API (JSON)
           ↓
Server Side:
    FastAPI (Framework)
    SQLModel (ORM)
    SQLAlchemy (Database ORM)
    SQLite (Persistence)
    Python File I/O (Storage)
```

## Security Considerations

```
✓ CORS enabled for development
✓ Input validation on backend
✓ Secure file upload handling
✓ SQL injection prevention (SQLModel)
✓ Type validation (Pydantic)
✓ File path sanitization

Future:
→ JWT authentication
→ Role-based access control
→ Rate limiting
→ Input sanitization for XSS
→ HTTPS enforcement
```

---

**System Status**: Production-ready with development settings
