# 🚀 Quick Deployment Guide

Deploy your Oracle RAG Assistant privately on Streamlit Cloud in 5 minutes!

## ✅ Prerequisites Complete
- ✅ Code pushed to GitHub: `MajorAbdullah/oracle-rag-assistant`
- ✅ Streamlit configuration added
- ✅ Vector database included (no setup needed on cloud!)
- ✅ Secrets template created

## 🎯 Steps to Deploy

### 1. Go to Streamlit Cloud
Visit: **https://share.streamlit.io**

### 2. Sign In with GitHub
- Click "Continue with GitHub"
- Authorize Streamlit to access your repositories

### 3. Create New App
Click **"New app"** button and fill in:

```
Repository: MajorAbdullah/oracle-rag-assistant
Branch: main
Main file path: oracle_learning_ui.py
App URL: oracle-rag-assistant (or your choice)
```

### 4. Add Your Secret (IMPORTANT!)
Before deploying, click **"Advanced settings"** → **"Secrets"**

Add this (replace with your actual API key):
```toml
GOOGLE_API_KEY = "AIzaSyAB-nZ0o5Fdva3Ibi6f5LIxuySkNNk5Ats"
```

Click **"Save"**

### 5. Deploy!
Click **"Deploy!"** button

Wait 2-5 minutes for deployment...

### 6. Make It Private 🔐

Once deployed, click **"⚙️ Settings"** → **"Sharing"**

Choose your privacy option:

**Option A: Private (Owner Only)**
```
Toggle "Make this app public" to OFF
Only you can access it
```

**Option B: Invite Specific People**
```
Toggle "Make this app public" to OFF
Click "Invite viewers"
Add email addresses
They must sign in to access
```

Click **"Save"**

## 🎉 Done!

Your app is now live at:
```
https://oracle-rag-assistant-[username].streamlit.app
```

Only authorized users can access it!

## 📖 Need More Details?

See **DEPLOYMENT.md** for:
- Password protection setup
- Troubleshooting guide
- Advanced configuration
- Security best practices

---

**Happy deploying! 🚀**
