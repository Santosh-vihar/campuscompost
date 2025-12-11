# CampusCompost - Render.com Deployment Guide

## Step-by-Step Deployment to Render.com (FREE)

### Prerequisites
- GitHub account (you'll use this to log in)
- Your project already committed to Git (✅ Done)

---

## **Step 1: Push Your Code to GitHub**

1. Create a new repository on GitHub (https://github.com/new)
   - Name it: `campuscompost`
   - Don't initialize with README (you already have one)
   - Click "Create repository"

2. Push your code to GitHub:
   ```powershell
   cd D:\gfg
   git remote add origin https://github.com/YOUR_USERNAME/campuscompost.git
   git branch -M main
   git push -u origin main
   ```

---

## **Step 2: Deploy on Render.com**

### 2.1 Sign Up / Login to Render.com
1. Go to https://render.com
2. Click "Get Started" (top right)
3. Click "Continue with GitHub"
4. Authorize Render to access your GitHub account

### 2.2 Create a New Web Service
1. Dashboard → **New +** → **Web Service**
2. Select your `campuscompost` repository
3. Click **Connect**

### 2.3 Configure the Service
Fill in these settings:

| Field | Value |
|-------|-------|
| **Name** | campuscompost |
| **Environment** | Python 3 |
| **Region** | Choose nearest (US/EU) |
| **Branch** | main |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn main:app --host 0.0.0.0 --port $PORT` |

### 2.4 Environment Variables
Click **Advanced** → **Add Environment Variable**

Add this variable:
```
USE_CLOUD=False
```

(This keeps the local SQLite database)

### 2.5 Deploy
1. Click **Create Web Service**
2. Wait 3-5 minutes for deployment
3. Your app will be live at: `https://campuscompost.onrender.com`

---

## **Step 3: Access Your Live Application**

Once deployed:
- **Login Page**: `https://campuscompost.onrender.com/`
- **Buyer Page**: `https://campuscompost.onrender.com/buyer.html`
- **Seller Page**: `https://campuscompost.onrender.com/seller.html`
- **API Docs**: `https://campuscompost.onrender.com/docs`

---

## **Step 4: Test Your Deployment**

1. Open your deployed URL in browser
2. Test login with existing account:
   - Email: `farmer1@example.com`
   - Password: `123456`
3. Test signup with a new account
4. Test buyer/seller features

---

## **If You Get Errors**

### **Error: "Could not find files"**
- Make sure `requirements.txt` is committed
- Run: `git push origin main` again

### **Error: "Module not found"**
- Check that Python files are in root directory
- All HTML files (`login.html`, `buyer.html`, `seller.html`) must be in root

### **Error: "Port issues"**
- The `main.py` already handles dynamic port assignment
- Render automatically sets `$PORT` environment variable

---

## **How to Undo if Problems Occur**

Your backup is safe:
```powershell
git reset --hard ae19e09
```

This restores your pre-deployment version.

---

## **Key Points**

✅ **Free Forever**: Render free tier never expires (but sleeps after 15 min inactivity)
✅ **Auto Deploy**: Every time you push to GitHub, Render redeploys automatically
✅ **Data Persisted**: SQLite database stored on Render's filesystem
✅ **HTTPS**: Your site gets free SSL certificate automatically

---

## **Important Notes for Production**

Currently using SQLite (simple, local). For production with many users, consider:
- Switching to PostgreSQL (free tier on Render)
- Storing uploads on cloud storage (AWS S3, Google Cloud Storage)
- Adding authentication JWT tokens instead of localStorage

---

**Ready to deploy? Follow Steps 1-3 above!**
