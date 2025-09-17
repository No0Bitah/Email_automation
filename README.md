# Gmail API Secure Sender

A secure, production-ready Python script to send emails with attachments using the **Gmail API** and **OAuth 2.0**.

This README explains how to set up Google Cloud credentials, install dependencies, run the script, configure environment variables, and follow security best practices.

---

## 🚀 Quick setup on Google Cloud

1. Go to the Cloud Console: [https://console.cloud.google.com/](https://console.cloud.google.com/)  
2. Create a project (or select an existing one).  
3. Enable the **Gmail API** for the project.  
4. Create **OAuth 2.0 Client ID credentials**:
   - Application type: **Desktop app** (for quickstart/installed app flow).  
   - Download the generated `credentials.json` and place it in your project directory.  

### 🔑 Notes
1. For **production web apps**, use the Web OAuth flow with proper redirect URIs.  
2. For **server-to-server automation** in a Workspace domain, consider Service Accounts + domain-wide delegation (admin required). ⚠️ Do **not** use service accounts for consumer Gmail accounts.  
3. Ensure the sender Gmail account is added as a **test user** if the OAuth app is still in "testing" mode:  
   [OAuth consent screen test users](https://console.cloud.google.com/auth/audience).  
4. After the first run, a `token.json` file will be created. It contains the user's access and refresh tokens. **Keep it secure.**

---

## 📦 Install Python dependencies

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
