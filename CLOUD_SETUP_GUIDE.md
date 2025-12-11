# Google Cloud SQL Setup Guide for CampusCompost

## What is Google Cloud?
Google Cloud is a platform that provides servers and databases hosted on the internet. Instead of storing your database locally on your computer, it's stored on Google's secure servers that you can access from anywhere.

**Benefits:**
- ✅ Access your database from anywhere (phone, home, office)
- ✅ Automatic backups
- ✅ High security
- ✅ Scalable (grows with your needs)
- ✅ Free tier for 90 days with $300 credits

---

## Complete Setup Steps

### Step 1: Install Required Python Package
In your PowerShell (with venv activated):
```powershell
pip install PyMySQL
```

### Step 2: Create Google Cloud Account
1. Go to [cloud.google.com](https://cloud.google.com)
2. Click **"Try free"**
3. Sign up with your Google account
4. Add a payment method (won't be charged during free tier)

### Step 3: Create Project in Google Cloud Console
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Click the project dropdown (top bar)
3. Click **"NEW PROJECT"**
4. **Project name**: `CampusCompost`
5. Click **CREATE**
6. Wait for it to switch to your new project

### Step 4: Enable Cloud SQL API
1. In the search bar (top), type: `Cloud SQL Admin API`
2. Click on it
3. Click **ENABLE**
4. Wait 30 seconds

### Step 5: Create Cloud SQL Instance (MySQL Database)
1. Search for: `Cloud SQL`
2. Click on **Cloud SQL**
3. Click **CREATE INSTANCE**
4. Choose **MySQL** (for compatibility with most apps)
5. Fill in:
   - **Instance ID**: `campuscompost-db` (all lowercase, no spaces)
   - **Password**: Create strong password (Example: `Secure@Pass123`) - SAVE THIS
   - **Region**: Choose closest to you
     - India: `asia-south1-a`
     - USA: `us-central1-a`
     - Europe: `europe-west1-b`
   - **Zonal availability**: Single zone (for free tier)
6. Scroll down → Click **CREATE INSTANCE**
7. **WAIT 5-10 MINUTES** - this is normal

### Step 6: Create Database
1. Click on your instance name (`campuscompost-db`)
2. Go to **DATABASES** tab (left sidebar)
3. Click **CREATE DATABASE**
4. **Database name**: `campuscompost`
5. Click **CREATE**

### Step 7: Create Database User
1. Go to **USERS** tab (left sidebar)
2. Click **CREATE USER**
3. **User name**: `campususer`
4. **Password**: Create strong password (Example: `UserPass@456`) - SAVE THIS
5. Click **CREATE**

### Step 8: Configure Network Access
1. Go to **CONNECTIONS** tab
2. Click on **Public IP**
3. Click **ADD A NETWORK**
4. **Network name**: `My Home`
5. **Network**: `0.0.0.0/0` (allows access from anywhere - for development only)
6. Click **DONE** → **SAVE**

⚠️ **Security Note**: For production, use your specific IP instead of `0.0.0.0/0`

### Step 9: Get Connection Details
1. In the instance overview, copy the **Public IP address** (it looks like `34.123.456.789`)
2. You now have:
   - **Host**: [Your Public IP]
   - **Username**: `campususer`
   - **Password**: [Your user password]
   - **Database**: `campuscompost`

---

## How Your App Connects

### Configuration File (.env)
The `.env` file in your project tells your app where to connect:

```env
USE_CLOUD=True
DB_HOST=34.123.456.789
DB_USER=campususer
DB_PASSWORD=UserPass@456
DB_NAME=campuscompost
```

Replace the IP and password with your actual values.

### How It Works (Beginner Explanation)

When your app runs:
1. It reads the `.env` file
2. It creates a connection string like:
   ```
   mysql+pymysql://campususer:UserPass@456@34.123.456.789/campuscompost
   ```
3. This is like a URL that says: "Connect to this database server using these credentials"
4. All data (requests, buyers, sellers) is stored on Google's servers instead of your computer

---

## Using Local vs Cloud Database

### Option 1: Local Development (SQLite)
```env
USE_CLOUD=False
```
- Database stored on your computer: `campuscompost.db`
- Fastest for development
- Can't access from other computers
- Default setting ✅

### Option 2: Cloud Database (MySQL on Google Cloud)
```env
USE_CLOUD=True
DB_HOST=YOUR_PUBLIC_IP
DB_USER=campususer
DB_PASSWORD=your_password
DB_NAME=campuscompost
```
- Database on Google servers
- Access from anywhere
- Shareable with team members
- Automatic backups

---

## Running Your App with Google Cloud

### First Time Setup:
1. Open `.env` file
2. Change `USE_CLOUD=False` to `USE_CLOUD=True`
3. Fill in your Google Cloud details:
   ```env
   DB_HOST=34.123.456.789
   DB_USER=campususer
   DB_PASSWORD=UserPass@456
   DB_NAME=campuscompost
   ```
4. Save file

### Run the App:
```powershell
# In PowerShell with venv activated
uvicorn main:app --reload
```

Your app will now store/retrieve data from Google Cloud! 🎉

---

## Testing the Connection

To verify your database connection works:

1. Create a request on your app
2. Go to Google Cloud Console → Cloud SQL → Your instance
3. Go to **SQL EDITOR** tab
4. Run this query:
   ```sql
   SELECT COUNT(*) as total_requests FROM pickrequest;
   ```
5. You should see your requests listed!

---

## Common Issues & Solutions

| Problem | Solution |
|---------|----------|
| `Connection refused` | Check if Public IP is correct and network access is enabled |
| `Access denied for user` | Verify username and password in `.env` file |
| `Unknown database` | Check if database `campuscompost` exists in Cloud SQL |
| `Timeout` | Check if your network allows outbound connection to port 3306 |

---

## Pricing (Don't Worry!)

**Free Tier ($300 for 90 days):**
- 1 Cloud SQL instance (9GB storage)
- Free for small projects
- Plenty for development and testing

**After Free Tier:**
- ~$3.50/month for basic usage
- Scales up only if you get many users

---

## Next Steps

1. ✅ Set up Google Cloud account
2. ✅ Create Cloud SQL instance
3. ✅ Update `.env` file
4. ✅ Run your app with cloud database
5. Test by creating requests and verifying in Google Cloud Console

Good luck! 🚀
