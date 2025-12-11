# Testing Guide

## Prerequisites
- Backend running: `uvicorn main:app --reload`
- Frontend open in browser: `http://localhost:8080/index.html`

## Test Scenarios

### 1. Create a Pickup Request
**Steps:**
1. Fill in all required fields:
   - Title: "Hostel Canteen Leftovers"
   - Location: "North Hostel Kitchen"
   - Weight: 15.5
   - Type: "Cooked"
   - Photo: (optional - select an image)
2. Click "Create Request"
3. Verify: Green success notification appears
4. Verify: Form resets
5. Verify: New request appears in "All Requests" and "Open Requests" tabs
6. Verify: Stats update (Total Requests increases)

### 2. View All Requests
**Steps:**
1. Navigate to "All Requests" tab
2. Verify: All created requests are listed
3. Verify: Each card shows title, location, weight, type, and status badge

### 3. Filter by Status
**Steps:**
1. Create multiple requests with different statuses
2. Click "Open Requests" tab
3. Verify: Only open requests appear with count
4. Click "Accepted" tab
5. Verify: Only accepted requests appear with count
6. Click "Completed" tab
7. Verify: Only completed requests appear with count

### 4. Accept a Request
**Steps:**
1. Go to "Open Requests" tab
2. Click "Accept" button on any open request
3. Verify: Buyer selection modal opens
4. Verify: All buyers are listed with name, contact, location
5. Click on a buyer
6. Verify: Modal closes, success notification shows
7. Verify: Request moves to "Accepted" tab
8. Verify: Button changes to "Mark Complete"
9. Verify: Stats update (Accepted count increases)

### 5. Mark Request as Complete
**Steps:**
1. Go to "Accepted" tab
2. Click "Mark Complete" button
3. Verify: Confirmation dialog appears
4. Click OK
5. Verify: Success notification shows
6. Verify: Request moves to "Completed" tab
7. Verify: Stats update (Completed count increases)
8. Verify: Request card shows completed styling (darker)

### 6. Photo Upload and Preview
**Steps:**
1. Fill in a request form
2. Click "Choose File" for photo
3. Select an image
4. Verify: Image preview appears below file input
5. Submit the form
6. Verify: Photo appears in request card
7. Verify: Photo is stored in uploads/ directory

### 7. Auto-Refresh Feature
**Steps:**
1. Open frontend in browser
2. Create a request in another window/tab
3. Wait 10 seconds
4. Verify: New request appears without manual refresh
5. Verify: Stats update automatically

### 8. Real-time Statistics
**Steps:**
1. Start with empty database (delete campuscompost.db)
2. Create a request (weight: 20 kg)
3. Verify: "Total Requests" = 1, "kg Waste Processed" = 20
4. Accept the request
5. Verify: "Accepted" = 1
6. Complete the request
7. Verify: "Completed" = 1

### 9. Form Validation
**Steps:**
1. Try to submit empty form
2. Verify: Browser shows "Please fill out this field" messages
3. Fill some fields but not all required ones
4. Verify: Cannot submit
5. Fill all required fields
6. Verify: Can submit

### 10. Tab Count Updates
**Steps:**
1. Create multiple requests
2. Verify: Tab titles show counts
   - Open Requests (3)
   - Accepted Requests (0)
   - Completed Requests (0)
3. Accept a request
4. Verify: Counts update to:
   - Open Requests (2)
   - Accepted Requests (1)
   - Completed Requests (0)

### 11. Error Handling
**Steps - Test Network Error:**
1. Stop the backend server
2. Try to create a request
3. Verify: Error notification appears
4. Restart backend
5. Try again
6. Verify: Works correctly

**Steps - Test Invalid Data:**
1. Try to submit with non-numeric weight
2. Verify: Form validation prevents submission

## Visual Checks

- [ ] Color scheme is consistent (green primary color)
- [ ] Buttons change color on hover
- [ ] Cards lift up on hover
- [ ] Status badges are color-coded
- [ ] Icons load correctly from Font Awesome
- [ ] Layout is responsive (test on different screen sizes)
- [ ] Text is readable with good contrast
- [ ] No overlapping elements
- [ ] Modal appears centered on screen
- [ ] Notifications appear in top-right corner

## Performance Checks

- [ ] Form submission < 2 seconds
- [ ] Request listing loads < 1 second
- [ ] Modal opens smoothly without lag
- [ ] Auto-refresh doesn't cause flickering
- [ ] No console errors (check F12)

## Browser Compatibility

Test on:
- [ ] Chrome/Edge (Recommended)
- [ ] Firefox
- [ ] Safari (if available)
- [ ] Mobile browser (responsive mode)

## API Endpoint Testing (Using Postman/curl)

### Create Request
```
POST http://localhost:8000/requests
Content-Type: multipart/form-data

Fields:
- title: "Test Request"
- location: "Test Location"
- weight_kg: 10
- waste_type: "cooked"
- photo: (optional file)
```

### Get All Requests
```
GET http://localhost:8000/requests
```

### Get Open Requests
```
GET http://localhost:8000/requests?status=open
```

### Get Buyers
```
GET http://localhost:8000/buyers
```

### Accept Request
```
POST http://localhost:8000/requests/1/accept
Content-Type: application/json

{
  "buyer_id": 1
}
```

### Complete Request
```
POST http://localhost:8000/requests/1/complete
```

### Get Statistics
```
GET http://localhost:8000/stats
```

## Checklist for Production Readiness

- [ ] All tests passed
- [ ] No console errors
- [ ] All features working
- [ ] Database has sample data (buyers)
- [ ] File upload directory exists
- [ ] CORS properly configured
- [ ] Error messages are user-friendly
- [ ] Loading states show for async operations
- [ ] Confirmations shown before destructive actions
- [ ] Mobile responsive design working

---

**Status**: Ready for testing!
