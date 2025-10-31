# Deploying Oracle RAG Assistant to Streamlit Cloud (Private)

This guide will walk you through deploying your Oracle RAG Assistant as a **private** Streamlit Cloud app.

## 📋 Prerequisites

1. GitHub account (you already have this: MajorAbdullah)
2. Streamlit Cloud account (free tier available)
3. Google Gemini API key
4. Your repository pushed to GitHub ✅

## 🚀 Deployment Steps

### Step 1: Sign Up for Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "Sign up" or "Continue with GitHub"
3. Authorize Streamlit to access your GitHub account
4. Select the repositories you want Streamlit to access (or grant access to all)

### Step 2: Deploy Your App

1. Click "New app" button in Streamlit Cloud dashboard
2. Fill in the deployment form:
   - **Repository**: `MajorAbdullah/oracle-rag-assistant`
   - **Branch**: `main`
   - **Main file path**: `oracle_learning_ui.py`
   - **App URL**: Choose a custom URL (e.g., `oracle-rag-assistant`)

3. Click "Advanced settings" (optional but recommended):
   - **Python version**: 3.9 or higher
   - **Secrets**: We'll add this in the next step

### Step 3: Configure Secrets (Important!)

Streamlit Cloud uses secrets instead of `.env` files for security.

1. In your app settings, click "⚙️ Settings" (bottom right)
2. Go to the "Secrets" section
3. Add your secrets in TOML format:

```toml
# Google Gemini API Key
GOOGLE_API_KEY = "AIzaSyAB-nZ0o5Fdva3Ibi6f5LIxuySkNNk5Ats"
```

4. Click "Save"

### Step 4: Make Your App Private

**This is the key step for privacy!**

1. Go to your app's settings (⚙️ Settings)
2. Navigate to "Sharing" section
3. Select one of these privacy options:

   **Option A: Private to You Only**
   - Toggle "Make this app public" to **OFF**
   - Only you (the owner) can access the app
   - You'll need to sign in to Streamlit Cloud to view it

   **Option B: Share with Specific People (Email Whitelist)**
   - Toggle "Make this app public" to **OFF**
   - Click "Invite viewers"
   - Add email addresses of people who should have access
   - They'll receive an email invitation
   - They must sign in with that email to access

   **Option C: Password Protected**
   - Keep "Make this app public" **ON**
   - Add password protection in your app code (see below)

4. Click "Save"

### Step 5: Wait for Deployment

- Streamlit Cloud will automatically install dependencies from `requirements.txt`
- Build process takes 2-5 minutes typically
- Watch the logs for any errors
- Once deployed, you'll see "Your app is live! 🎉"

### Step 6: Access Your Private App

- Your app URL will be: `https://oracle-rag-assistant-[your-username].streamlit.app`
- Or a custom URL if you're on a paid plan
- Only authorized users can access it based on your privacy settings

## 🔐 Additional Privacy Options

### Option: Add Password Protection in Code

For extra security, you can add password protection directly in your app:

1. Create a new file `streamlit_app_auth.py`:

```python
import streamlit as st
import hashlib

def check_password():
    """Returns `True` if the user had the correct password."""

    def password_entered():
        """Checks whether a password entered by the user is correct."""
        if hashlib.sha256(st.session_state["password"].encode()).hexdigest() == st.secrets["password_hash"]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]  # Don't store password
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        # First run, show input for password
        st.text_input(
            "🔐 Password", type="password", on_change=password_entered, key="password"
        )
        st.warning("Please enter the password to access this app.")
        return False
    elif not st.session_state["password_correct"]:
        # Password incorrect, show input + error
        st.text_input(
            "🔐 Password", type="password", on_change=password_entered, key="password"
        )
        st.error("😕 Password incorrect")
        return False
    else:
        # Password correct
        return True
```

2. Add to your Streamlit Cloud secrets:

```toml
# Generate hash: python -c "import hashlib; print(hashlib.sha256('your-password'.encode()).hexdigest())"
password_hash = "your-hashed-password-here"
```

3. Update `oracle_learning_ui.py` to use authentication:

```python
from streamlit_app_auth import check_password

# At the top of your main() function
if not check_password():
    st.stop()  # Don't continue if check_password is False
```

## 🔧 Update Config for Streamlit Cloud

Your `config.py` already loads from environment variables, but Streamlit Cloud uses `st.secrets`:

Create a small update to make it compatible:

```python
import streamlit as st

# Try to load from Streamlit secrets first, fallback to environment
try:
    GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
except:
    GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')
```

## 📊 Managing Your Deployed App

### View Logs
- Click "Manage app" → "Logs" to see real-time application logs
- Useful for debugging deployment issues

### Reboot App
- Click "⋮" menu → "Reboot app" to restart after changing secrets

### Update App
- Simply push changes to your `main` branch on GitHub
- Streamlit Cloud auto-deploys on every git push
- No manual redeployment needed!

### Monitor Usage
- Streamlit Cloud free tier includes:
  - 1 GB of storage
  - Unlimited public apps (or 1 private app)
  - Community Cloud resources

### Delete App
- Click "⋮" menu → "Delete app" to remove

## 🚨 Important Security Notes

### ⚠️ Never Commit Secrets
Your `.gitignore` already excludes:
- `.env` files ✅
- `.streamlit/secrets.toml` ✅

### ⚠️ Secrets in Streamlit Cloud
- Secrets are encrypted at rest
- Only accessible to your app at runtime
- Not visible in logs or public URLs

### ⚠️ Vector Database
- Your vector database is in `data/oracle_vector_db/`
- This is `.gitignore`d, so you need to either:
  1. Run `setup_oracle_kb.py` on first deploy, OR
  2. Remove it from `.gitignore` to include it in the repo

**Recommendation**: Since your knowledge base is pre-built, you can include it in the repo for faster deployments.

## 🎯 Privacy Summary

| Privacy Level | Access Control | Best For |
|--------------|----------------|----------|
| **Private (Owner Only)** | Only you can access | Personal use, testing |
| **Private (Email Whitelist)** | Specific email addresses | Team members, clients |
| **Password Protected** | Anyone with password | Controlled sharing |
| **Public** | Anyone with link | Open source, demos |

## 🐛 Troubleshooting

### "GOOGLE_API_KEY not found"
- Double-check secrets are saved in Streamlit Cloud settings
- Reboot the app after adding secrets
- Ensure TOML syntax is correct (no extra quotes)

### "No documents in knowledge base"
- Vector database is not in repo (it's `.gitignore`d)
- Solution: Remove `data/oracle_vector_db/` from `.gitignore` and commit it

### App won't start
- Check logs in Streamlit Cloud dashboard
- Verify `requirements.txt` has all dependencies
- Ensure Python version is compatible

### Slow first load
- ChromaDB initialization takes time
- Consider caching with `@st.cache_resource`

### Authentication not working
- Verify password hash is correct
- Check that `st.secrets["password_hash"]` exists
- Clear browser cache and try again

## 📈 Upgrading for More Privacy Features

Streamlit Cloud paid tiers offer:
- **Custom domains** (your-domain.com)
- **SSO/SAML authentication**
- **More resources** (CPU, RAM)
- **Priority support**
- **Multiple private apps**

Free tier is perfect for getting started with private apps!

## 📚 Resources

- [Streamlit Cloud Documentation](https://docs.streamlit.io/streamlit-community-cloud)
- [Secrets Management](https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app/secrets-management)
- [Authentication Tutorial](https://docs.streamlit.io/knowledge-base/deploy/authentication-without-sso)

---

**Ready to deploy? Let's get your Oracle RAG Assistant live! 🚀**
