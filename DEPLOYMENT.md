# COVID-19 Testing Management System - Deployment Guide

## 🚀 Deploy to Render

This guide will help you deploy your Django application to Render with PostgreSQL database.

---

## ✅ Files Already Configured

The following files have been created and configured for you:

- ✅ `requirements.txt` - Updated with production dependencies
- ✅ `build.sh` - Build script for Render
- ✅ `runtime.txt` - Python version specification
- ✅ `Procfile` - Process file for deployment
- ✅ `render.yaml` - Render configuration (optional)
- ✅ `settings.py` - Updated for production

---

## 📋 Step-by-Step Deployment

### **STEP 1: Push to GitHub**

First, push your code to GitHub:

```bash
cd D:\LP4

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit changes
git commit -m "Prepare for Render deployment"

# Create GitHub repository at github.com/new
# Then add remote and push:
git remote add origin https://github.com/YOUR_USERNAME/covid19-testing-system.git
git branch -M main
git push -u origin main
```

---

### **STEP 2: Sign Up on Render**

1. Go to https://render.com/
2. Click **"Get Started"** or **"Sign Up"**
3. Sign up with GitHub (recommended)
4. Authorize Render to access your repositories

---

### **STEP 3: Create PostgreSQL Database**

1. On Render Dashboard, click **"New +"** button
2. Select **"PostgreSQL"**
3. Fill in details:
   - **Name:** `covid19-testing-db`
   - **Database:** `covid19_db`
   - **User:** Leave as auto-generated
   - **Region:** Choose closest (e.g., Oregon)
   - **PostgreSQL Version:** 15 (default)
   - **Plan:** Free
4. Click **"Create Database"**
5. Wait for database to be **"Available"** (1-2 minutes)
6. Once ready, click on the database name
7. Scroll to **"Connections"** section
8. Copy the **"Internal Database URL"** (starts with `postgresql://`)
   - Keep this URL handy, you'll need it in Step 5

---

### **STEP 4: Create Web Service**

1. On Render Dashboard, click **"New +"** button
2. Select **"Web Service"**
3. If prompted, connect your GitHub account
4. Find and select your repository: `covid19-testing-system`
5. Click **"Connect"**

Configure the web service:

**Basic Settings:**
- **Name:** `covid19-testing-system` (or any name you prefer)
- **Region:** Same as your database (e.g., Oregon)
- **Branch:** `main`
- **Root Directory:** (leave empty)
- **Runtime:** `Python 3`

**Build & Deploy:**
- **Build Command:**
  ```bash
  ./build.sh
  ```
- **Start Command:**
  ```bash
  gunicorn covid19_project.wsgi:application
  ```

**Instance Type:**
- Select **"Free"**

---

### **STEP 5: Add Environment Variables**

Scroll down to **"Environment Variables"** section.

Click **"Add Environment Variable"** and add these one by one:

1. **PYTHON_VERSION**
   - Key: `PYTHON_VERSION`
   - Value: `3.11.0`

2. **SECRET_KEY**
   - Key: `SECRET_KEY`
   - Value: Generate a random string (50+ characters)
   - Example: `django-production-secret-key-make-this-long-and-random-12345678901234567890`

3. **DEBUG**
   - Key: `DEBUG`
   - Value: `False`

4. **DATABASE_URL**
   - Key: `DATABASE_URL`
   - Value: Paste the Internal Database URL from Step 3
   - Should look like: `postgresql://user:password@host/database`

---

### **STEP 6: Deploy**

1. Click **"Create Web Service"** button at the bottom
2. Render will start building your application
3. Monitor the build logs in real-time

**Build Process (5-10 minutes):**
- ✅ Installing dependencies
- ✅ Collecting static files
- ✅ Running migrations
- ✅ Seeding database
- ✅ Starting gunicorn

4. Wait for status to show **"Live"**

---

### **STEP 7: Access Your Application**

Once deployed:

1. Your app URL will be: `https://covid19-testing-system.onrender.com` (or your chosen name)
2. Click the URL to open your application
3. You should see your COVID-19 Testing System homepage! 🎉

---

## 🔐 Login Credentials

Use these credentials to login to your deployed application:

**Admin Account:**
- Username: `admin`
- Password: `admin123`

**Test User Accounts:**
- Username: `john_doe` | Password: `password123`
- Username: `jane_smith` | Password: `password123`
- Username: `michael_brown` | Password: `password123`

---

## 🔧 Troubleshooting

### **Issue 1: "Permission denied: ./build.sh"**

**Solution:** Make build.sh executable before pushing:

```bash
git update-index --chmod=+x build.sh
git add build.sh
git commit -m "Make build.sh executable"
git push origin main
```

Then manually redeploy on Render.

---

### **Issue 2: "ModuleNotFoundError: No module named 'dj_database_url'"**

**Solution:** Make sure `requirements.txt` includes all dependencies:

```txt
Django>=5.0,<6.0
pillow>=10.0.0
gunicorn==21.2.0
whitenoise==6.6.0
psycopg2-binary==2.9.9
dj-database-url==2.1.0
```

Push changes and redeploy.

---

### **Issue 3: "DisallowedHost" Error**

**Solution:** This should be fixed with `ALLOWED_HOSTS = ['*']` in settings.py.

If still occurring, add your specific Render domain:

```python
ALLOWED_HOSTS = ['covid19-testing-system.onrender.com', 'localhost', '127.0.0.1']
```

---

### **Issue 4: Static Files Not Loading (CSS missing)**

**Solution:** 

1. Make sure `WhiteNoiseMiddleware` is in MIDDLEWARE (already added)
2. Run collectstatic in build.sh (already included)
3. Check that `STATICFILES_STORAGE` is set (already configured)

If still not working, manually trigger:

```bash
# In Render Shell
python manage.py collectstatic --noinput
```

---

### **Issue 5: Database Connection Error**

**Solution:**

1. Verify DATABASE_URL environment variable is correct
2. Make sure PostgreSQL database status is "Available"
3. Use the "Internal Database URL" not "External"
4. Check that `psycopg2-binary` is in requirements.txt

---

### **Issue 6: "No such table" Error**

**Solution:**

Make sure migrations ran in build.sh. Check build logs for:

```
Running migrations...
```

If migrations didn't run, manually trigger in Render Shell:

```bash
python manage.py migrate
python manage.py seed_data
```

---

### **Issue 7: Build Takes Too Long or Times Out**

**Solution:**

- First deploy takes 5-10 minutes (normal)
- If timeout, try again - Render will use cached dependencies
- Free tier has limited resources, be patient

---

## 🔄 Redeploying After Changes

Whenever you make changes locally:

```bash
# Make your changes
# Test locally first

# Commit and push
git add .
git commit -m "Description of changes"
git push origin main

# Render will auto-deploy (if enabled)
# Or manually trigger deploy on Render dashboard
```

---

## 📊 Render Free Tier Limits

- **Hours:** 750 hours/month (about 31 days)
- **Sleep:** App sleeps after 15 minutes of inactivity
- **Wake:** First request takes 30-60 seconds to wake up
- **Database:** 90 days retention for free tier
- **Bandwidth:** Fair use policy

**Note:** For production, consider upgrading to paid tier.

---

## ✅ Post-Deployment Checklist

After successful deployment:

- [ ] Homepage loads correctly
- [ ] Can register new user
- [ ] Can login as user
- [ ] Can login as admin
- [ ] Can book COVID test
- [ ] Dashboard shows statistics
- [ ] Admin can manage phlebotomists
- [ ] Reports generate correctly
- [ ] Static files (CSS) load properly
- [ ] Forms validate correctly
- [ ] All features work as expected

---

## 🎯 Production Best Practices

### Security

1. **Change Default Passwords:**
   ```bash
   # Access Render Shell and run:
   python manage.py changepassword admin
   ```

2. **Use Strong SECRET_KEY:**
   - Generate new: https://djecrety.ir/
   - Update environment variable

3. **Set DEBUG to False:**
   - Already configured in environment variables

### Monitoring

1. **Check Logs:**
   - Go to Render Dashboard → Your Service → Logs
   - Monitor for errors

2. **Set Up Alerts:**
   - Configure email notifications in Render

### Backups

1. **Database Backups:**
   - Render Free tier: 90-day retention
   - Paid tier: More options available

2. **Export Data Periodically:**
   ```bash
   python manage.py dumpdata > backup.json
   ```

---

## 🌐 Custom Domain (Optional)

To use your own domain:

1. Go to your web service settings
2. Click "Custom Domains"
3. Add your domain
4. Update DNS records as instructed
5. Wait for SSL certificate provisioning

---

## 📞 Support

- **Render Documentation:** https://render.com/docs
- **Django Documentation:** https://docs.djangoproject.com/
- **Project Issues:** Check GitHub issues or contact development team

---

## 🎉 Success!

Your COVID-19 Testing Management System is now live on Render!

**Live URL:** `https://your-app-name.onrender.com`

Share this URL with your team, evaluators, or users.

---

**Deployment Date:** _______________  
**Deployed By:** _______________  
**Version:** 1.0.0

