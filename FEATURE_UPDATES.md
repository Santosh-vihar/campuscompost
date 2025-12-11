# Updates Complete: Delete & Cancel Order Features

## What's New ✅

### 1. **Delete Button Now Works** 🗑️
- Fixed delete functionality in seller dashboard
- Can only delete **open** requests (not accepted/completed ones)
- Click trash icon to delete your listing
- Confirmation prompt appears before deletion

### 2. **Cancel Order Feature** ❌
- Buyers can cancel accepted orders from their profile
- When cancelled, order goes back to **OPEN** status for other buyers
- Seller sees the order available again
- Both seller and buyer get confirmation

### 3. **New Buyer Profile Page** 👤
- New file: `buyer_profile.html`
- Shows all your (buyer's) accepted orders
- View order details
- Cancel orders you accepted
- See your profile information

---

## Files Modified

### Backend (`main.py`)
✅ Added `DELETE /requests/{req_id}` endpoint
- Deletes open requests only
- Sellers can remove their own listings

✅ Added `POST /requests/{req_id}/cancel` endpoint
- Cancels accepted orders
- Sets status back to OPEN
- Removes buyer_id so other buyers can accept

### Frontend Changes

#### `seller.html`
✅ Fixed delete button JavaScript
```javascript
// Now actually calls the API
deleteListing(id) → sends DELETE request → deletes from database
```

✅ Delete button only shows for OPEN requests
- Accepted/Completed orders can't be deleted

#### `buyer.html`
✅ Added "My Orders" button in navbar
- Links to new buyer profile page

#### `buyer_profile.html` (NEW)
✅ Complete buyer order management page with:
- Profile info display
- List all your accepted orders
- Cancel button for accepted orders
- Order status badges
- Order details (location, weight, type, date)

---

## How to Use

### As a Seller:
1. Go to Dashboard → My Listings
2. For **OPEN** listings: Click trash icon to delete
3. For **ACCEPTED** listings: Click checkmark to mark as completed

### As a Buyer:
1. On home page: Browse and accept orders
2. Click **"My Orders"** button in navbar (or go to buyer_profile.html)
3. View all your accepted orders
4. Click **"Cancel Order"** to cancel any accepted order
5. Order goes back to OPEN for other buyers

---

## API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| DELETE | `/requests/{id}` | Delete open request |
| POST | `/requests/{id}/cancel` | Cancel accepted order |
| POST | `/requests/{id}/complete` | Mark as completed |
| POST | `/requests/{id}/accept` | Accept an order |
| GET | `/requests` | List all requests |
| GET | `/requests/buyer/{buyer_id}` | Get buyer's orders |

---

## Testing Steps

1. **Login as Seller**
   - Create a listing
   - Click trash icon to delete it ✅

2. **Login as Buyer** 
   - Accept an order
   - Click "My Orders" in navbar
   - See your accepted orders
   - Click "Cancel Order" button ✅

3. **Verify Cancel Works**
   - Logout & login as Seller
   - Should see cancelled order back as OPEN ✅

---

## Notes
- Delete only works for OPEN requests
- Cancel only works for ACCEPTED orders
- Deleted orders are permanently removed
- Cancelled orders go back to OPEN (not deleted)
- All changes save to Google Cloud database automatically

Happy ordering! 🌱
