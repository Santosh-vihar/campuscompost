# 🎯 Quick Reference Card - CampusCompost

## 📋 Startup Commands

### Backend (Terminal 1)
```powershell
cd d:\gfg
uvicorn main:app --reload
```
Expected: `Uvicorn running on http://0.0.0.0:8000`

### Frontend (Terminal 2)
```powershell
cd d:\gfg
python -m http.server 8080
```
Expected: `Serving HTTP on 0.0.0.0 port 8080`

### Browser
```
http://localhost:8080/index.html
```

---

## 🚀 First-Time Setup

```powershell
# 1. Install dependencies (ONE TIME)
pip install -r requirements.txt

# 2. Start backend (Terminal 1)
uvicorn main:app --reload

# 3. Start frontend (Terminal 2)
python -m http.server 8080

# 4. Open browser
http://localhost:8080/index.html

# 5. Create a test request
# Fill form → Click "Create Request"
```

---

## 📚 Documentation

| File | Purpose |
|------|---------|
| README.md | 📖 Full documentation |
| TESTING.md | ✅ Test procedures |
| TROUBLESHOOTING.md | 🔧 Problem solutions |
| ARCHITECTURE.md | 🏗️ System design |
| OVERVIEW.md | 📊 Complete overview |

---

## 🎮 User Workflow

### Create Request
```
1. Fill form (Title, Location, Weight, Type)
2. Optional: Add photo
3. Click "Create Request"
4. ✅ Success notification
```

### View Requests
```
1. Click "All Requests" tab
2. OR filter by: Open / Accepted / Completed
3. View request cards with details
```

### Accept Request
```
1. Click "Accept" button on request
2. Select buyer from modal
3. ✅ Request moves to "Accepted" tab
```

### Complete Request
```
1. Go to "Accepted" tab
2. Click "Mark Complete"
3. Confirm action
4. ✅ Request moves to "Completed" tab
```

---

## 🌐 API URLs

```
GET  http://localhost:8000/requests
GET  http://localhost:8000/requests?status=open
POST http://localhost:8000/requests
POST http://localhost:8000/requests/{id}/accept
POST http://localhost:8000/requests/{id}/complete
GET  http://localhost:8000/buyers
GET  http://localhost:8000/stats
```

---

## 🔍 Debug & Troubleshooting

### Check Backend
```powershell
curl http://localhost:8000/stats
```

### Check Frontend Console
```
Press F12 in browser → Console tab
Look for errors
```

### Check Network Requests
```
F12 → Network tab → Create request
See actual API call & response
```

### Restart Everything
```powershell
# Kill backend processes
Get-Process python | Stop-Process -Force

# Delete old database
rm campuscompost.db

# Restart backend
uvicorn main:app --reload
```

---

## 📊 Key Statistics

| Metric | Value |
|--------|-------|
| Total Requests | Auto-updated |
| Waste Processed (kg) | Auto-calculated |
| Accepted Requests | Auto-counted |
| Completed Requests | Auto-counted |
| Auto-Refresh Interval | 10 seconds |

---

## ⚙️ Configuration

### Change Backend Port
```powershell
uvicorn main:app --reload --port 9000
# Update API URL in index.html: const API = "http://localhost:9000"
```

### Change Frontend Port
```powershell
python -m http.server 9080
# Open: http://localhost:9080/index.html
```

### Change Auto-Refresh Rate
```javascript
// In index.html, find:
setInterval(refreshAllRequests, 10000);
// Change 10000 to desired milliseconds
```

### Add Custom Buyers
```python
# In main.py, on_startup() function:
sample = [
    Buyer(name="Your Name", contact="123", location="Location"),
]
```

---

## ✨ Features at a Glance

```
✅ Create requests with photos
✅ View 4 filtered tabs
✅ Real-time stats
✅ Interactive buyer selection
✅ Status tracking
✅ Mobile responsive
✅ Auto-refresh every 10 sec
✅ Professional UI
✅ Error handling
✅ Toast notifications
```

---

## 🆘 Common Issues

| Issue | Solution |
|-------|----------|
| "Failed to fetch" | Start backend on port 8000 |
| Photos not uploading | Check ./uploads/ directory exists |
| Modal won't open | Check browser console for errors |
| Stats show 0 | Create a request first |
| Page too slow | Reduce auto-refresh interval |
| Stuck on loading | Refresh page (Ctrl+R) |

---

## 🔐 Security Notes

- Currently allows all CORS origins
- For production: Restrict to your domain
- Credentials: Currently none (add JWT later)
- Database: SQLite (use PostgreSQL in production)

---

## 📱 Browser Support

| Browser | Status |
|---------|--------|
| Chrome | ✅ Excellent |
| Firefox | ✅ Excellent |
| Edge | ✅ Excellent |
| Safari | ✅ Good |
| Mobile | ✅ Responsive |

---

## 🎓 Technology Stack

```
Frontend:
├─ HTML5
├─ Bootstrap 5
├─ JavaScript (Fetch API)
└─ Font Awesome 6

Backend:
├─ FastAPI
├─ SQLModel
├─ SQLAlchemy
└─ SQLite

Tools:
├─ Uvicorn (Server)
├─ Pydantic (Validation)
└─ Python 3.8+
```

---

## 📈 What's Next?

- ✅ Setup & run (follow this guide)
- ✅ Test all features (see TESTING.md)
- ✅ Customize for your org
- ✅ Deploy when ready

---

## 🆘 Get Help

1. Check TROUBLESHOOTING.md for your issue
2. Review TESTING.md for test procedures
3. See ARCHITECTURE.md for system details
4. Read README.md for complete documentation

---

## 💡 Tips

```
💡 Auto-refresh happens every 10 seconds
💡 Photos preview before upload
💡 Status badges color-coded
💡 Modal auto-closes after selection
💡 Notifications dismiss after 4 seconds
💡 Database auto-creates on startup
💡 Buyers pre-populated
💡 No authentication needed locally
```

---

## ✅ Success Indicators

- Page loads without errors
- Can create a request
- Request appears in all tabs
- Stats update automatically
- Can accept with modal
- Can complete request
- Photos work
- No console errors (F12)

---

## 🎉 Ready to Go!

```
Backend:  ✅
Frontend: ✅
Database: ✅
API:      ✅
UI:       ✅
Docs:     ✅

START USING NOW! 🚀
```

---

**Quick Commands**
```powershell
# Backend
uvicorn main:app --reload

# Frontend
python -m http.server 8080

# Open
http://localhost:8080/index.html
```
