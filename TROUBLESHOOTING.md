# Troubleshooting Guide

## Common Issues & Solutions

### 1. "Failed to fetch" Error in Console

**Problem**: All API calls return "Failed to fetch"

**Solutions**:
- [ ] Is the backend server running?
  ```powershell
  # Check if process is running on port 8000
  netstat -ano | findstr :8000
  ```
  
- [ ] Start the backend if not running:
  ```powershell
  uvicorn main:app --reload
  ```

- [ ] Check if port 8000 is already in use:
  ```powershell
  # Kill the process using port 8000
  netstat -ano | findstr :8000
  taskkill /PID <PID> /F
  ```

- [ ] Verify API is accessible:
  ```powershell
  # Test with curl
  curl http://localhost:8000/stats
  ```

### 2. CORS Error (No 'Access-Control-Allow-Origin' header)

**Problem**: Browser blocks requests from frontend

**Cause**: CORS not properly configured or frontend opened with `file://` protocol

**Solutions**:
- [ ] Use an HTTP server instead of `file://`:
  ```powershell
  python -m http.server 8080
  # Then open http://localhost:8080/index.html
  ```

- [ ] Verify CORS middleware in `main.py`:
  ```python
  app.add_middleware(
      CORSMiddleware,
      allow_origins=["*"],  # This should be present
      allow_methods=["*"],
      allow_headers=["*"],
  )
  ```

### 3. Photos Not Uploading

**Problem**: File upload fails silently or shows error

**Solutions**:
- [ ] Check uploads directory exists:
  ```powershell
  ls ./uploads/
  # If missing, create it:
  mkdir uploads
  ```

- [ ] Verify file permissions:
  ```powershell
  # Check if directory is writable
  Test-Path ./uploads
  ```

- [ ] Check file size limits (browser default is usually 2GB)

- [ ] Verify file type is image:
  ```html
  <!-- Check the accept attribute -->
  <input type="file" accept="image/*">
  ```

- [ ] Check backend logs for specific error:
  ```
  Look for error messages in terminal where uvicorn is running
  ```

### 4. Database Errors

**Problem**: "Table already exists" or "Database locked"

**Solutions**:
- [ ] Delete the old database and restart:
  ```powershell
  rm campuscompost.db
  # Restart backend - new database will be created
  ```

- [ ] Verify database file is not locked:
  ```powershell
  # Close all connections
  ps | findstr python
  # Stop and restart backend
  ```

- [ ] Check database file permissions:
  ```powershell
  ls -la campuscompost.db
  ```

### 5. Form Validation Not Working

**Problem**: Can submit form with empty required fields

**Solutions**:
- [ ] Check HTML required attributes:
  ```html
  <input ... required>
  <!-- All required fields should have this -->
  ```

- [ ] Verify JavaScript is enabled in browser

- [ ] Clear browser cache:
  - Chrome: Ctrl+Shift+Delete
  - Firefox: Ctrl+Shift+Delete
  - Edge: Ctrl+Shift+Delete

### 6. Stats Not Updating

**Problem**: Dashboard statistics show zeros or don't update

**Solutions**:
- [ ] Check if requests are being created:
  ```powershell
  # Check database directly
  # The requests should appear in the requests table
  ```

- [ ] Verify auto-refresh is working:
  - Check browser console (F12 → Console tab)
  - Should see fetch requests every 10 seconds

- [ ] If stuck, manually refresh page: `Ctrl+R`

### 7. Modal Not Opening (Buyer Selection)

**Problem**: Clicking "Accept" button doesn't show modal

**Solutions**:
- [ ] Check browser console for JavaScript errors: `F12 → Console`

- [ ] Verify Bootstrap JavaScript is loaded:
  ```html
  <!-- Should be present in index.html -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
  ```

- [ ] Check if buyers are created in database:
  ```powershell
  # They should be seeded on startup
  # If not, restart backend
  ```

- [ ] Clear browser cache and reload

### 8. Notifications Not Showing

**Problem**: Success/error messages don't appear

**Solutions**:
- [ ] Check if notifications are hidden off-screen:
  - Look at top-right corner of page
  - May be behind other elements

- [ ] Verify CSS is loading properly:
  ```html
  <!-- Check in page source that Bootstrap CSS is loaded -->
  <!-- Should be in <head> -->
  ```

- [ ] Check JavaScript console for notification code errors

### 9. Button Stays Disabled After Click

**Problem**: "Create Request" button remains disabled after submission

**Solutions**:
- [ ] Look for JavaScript error in console (F12)

- [ ] If request failed, fix the error first

- [ ] Try reloading page: `Ctrl+R`

- [ ] Check network tab to see actual response from server

### 10. Data Not Persisting

**Problem**: Created requests disappear after page refresh

**Solutions**:
- [ ] Check database file exists:
  ```powershell
  ls campuscompost.db
  ```

- [ ] Verify backend didn't crash:
  - Check terminal where uvicorn is running
  - Look for error messages

- [ ] Check if database is writable:
  ```powershell
  Test-Path campuscompost.db -PathType Leaf
  ```

### 11. Port Already in Use

**Problem**: "Address already in use" error when starting backend

**Solutions**:
```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill it (replace XXXX with PID from above)
taskkill /PID XXXX /F

# Or use different port
uvicorn main:app --reload --port 8001
# Then change API URL in index.html to http://localhost:8001
```

### 12. Python Module Not Found

**Problem**: "ModuleNotFoundError: No module named 'fastapi'"

**Solutions**:
```powershell
# Reinstall requirements
pip install -r requirements.txt

# Or install specific package
pip install fastapi
pip install sqlmodel
pip install uvicorn

# Verify installation
pip list | findstr fastapi
```

### 13. Slow Page Load

**Problem**: Frontend takes long time to load requests

**Solutions**:
- [ ] Check if backend is slow:
  ```powershell
  # Test API directly
  curl http://localhost:8000/requests
  # Should be fast
  ```

- [ ] Check browser network tab (F12 → Network)
  - See which requests are slow
  - May need to optimize database queries

- [ ] Close unused browser tabs

- [ ] Check available memory:
  ```powershell
  Get-WmiObject -Class Win32_LogicalMemoryConfiguration
  ```

### 14. Images Not Loading

**Problem**: Photo thumbnails show broken image icon

**Solutions**:
- [ ] Check if uploads directory is accessible:
  ```powershell
  # Check if photos were actually saved
  ls ./uploads/
  ```

- [ ] Verify file paths are correct:
  - Backend should save relative path
  - Frontend needs to construct full URL

- [ ] Check backend logs for file save errors

### 15. Browser Compatibility Issues

**Problem**: App doesn't work in certain browser

**Browser Support**:
| Browser | Status | Min Version |
|---------|--------|-------------|
| Chrome | ✅ Fully supported | 90+ |
| Firefox | ✅ Fully supported | 88+ |
| Edge | ✅ Fully supported | 90+ |
| Safari | ✅ Supported | 14+ |
| IE | ❌ Not supported | - |

**Solutions**:
- [ ] Use modern browser (Chrome recommended)
- [ ] Update your browser to latest version
- [ ] Clear browser cache: Ctrl+Shift+Delete
- [ ] Try in Incognito/Private mode

---

## Debug Mode

### Enable Detailed Logging

**Backend (main.py)**:
```python
# Change this line
engine = create_engine(DATABASE_URL, echo=False)
# To
engine = create_engine(DATABASE_URL, echo=True)  # See SQL queries
```

### Browser Console Debugging

Press `F12` to open Developer Tools:
1. **Console Tab**: See JavaScript errors and logs
2. **Network Tab**: Monitor API requests
3. **Application Tab**: Check localStorage/cookies
4. **Elements Tab**: Inspect HTML structure

### Check API Responses

In browser console:
```javascript
// Manually test API
fetch('http://localhost:8000/stats')
  .then(r => r.json())
  .then(d => console.log(d))
  .catch(e => console.error(e))
```

---

## Getting Help

1. **Check Error Messages**
   - Browser console (F12)
   - Backend terminal output
   - Network response (F12 → Network tab)

2. **Verify Setup**
   - Run QUICKSTART.md steps again
   - Verify all dependencies installed
   - Check database exists

3. **Test in Isolation**
   - Test API endpoint directly with curl
   - Test frontend without backend
   - Test backend API response

4. **Clean Slate**
   - Delete `campuscompost.db`
   - Clear browser cache
   - Restart both frontend and backend

---

## Performance Tips

1. **Faster Startup**
   - Skip database recreation: Keep existing DB
   - Pre-seed more data

2. **Faster API Calls**
   - Add database indices for frequently queried fields
   - Implement caching for buyers list
   - Use pagination for large request lists

3. **Better Frontend Performance**
   - Reduce auto-refresh interval if data stable
   - Lazy load images
   - Minify CSS/JavaScript for production

---

**Still stuck?** Check the logs carefully - they usually contain the solution!
