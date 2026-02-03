# JD2Q - Supabase Setup Guide

## स्टेप-दर-स्टेप सेटअप

### 1. Supabase Project Setup

1. [supabase.com](https://supabase.com) पर जाएं और Sign Up करें
2. **New Project** क्लिक करें:
   - Project Name: `jd2q-app` (या कोई भी)
   - Database Password: Strong password (save करें)
   - Region: India (South Asia - Mumbai) select करें
   - Click **Create New Project**

### 2. Database Tables बनाएं

1. Supabase Dashboard में **SQL Editor** खोलें
2. `sql/01_create_tables.sql` की content copy करें और paste करें
3. **RUN** button click करें
4. फिर `sql/02_rls_policies.sql` को भी run करें

### 3. Email OTP Enable करें

1. **Authentication** → **Email** tab खोलें
2. **Enable Email Provider** - ON करें
3. **Enable email OTP** - ON करें (यह ज़रूरी है!)
4. Scroll down → **Email Templates** पर click करें
5. **Confirm signup** template को edit करें:

```html
<h2>आपका Verification Code</h2>
<p>Sign in करने के लिए यह code डालें:</p>
<h1 style="font-size: 32px; letter-spacing: 4px;">{{ .Token }}</h1>
<p>यह code 60 minutes में expire होगा।</p>
<p style="color: #666; font-size: 12px;">अगर आपने यह request नहीं की, तो इसे ignore करें।</p>
```

6. **Save** करें

### 4. Google OAuth Setup

#### A. Google Cloud Console

1. [console.cloud.google.com](https://console.cloud.google.com) पर जाएं
2. New Project बनाएं या existing select करें
3. **APIs & Services** → **OAuth consent screen**:
   - User Type: **External**
   - App name: `JD2Q`
   - User support email: आपकी email
   - Developer contact: आपकी email
   - Save and Continue
4. **Credentials** → **Create Credentials** → **OAuth 2.0 Client ID**:
   - Application type: **Web application**
   - Name: `JD2Q Flask App`
   - Authorized redirect URIs add करें:
     ```
     https://YOUR-PROJECT-REF.supabase.co/auth/v1/callback
     ```
   - **Create** click करें
   - **Client ID** और **Client Secret** copy करें

#### B. Supabase में Google Provider Enable करें

1. Supabase Dashboard → **Authentication** → **Providers**
2. **Google** को enabled करें
3. Google Cloud Console से copy किए हुए:
   - **Client ID** paste करें
   - **Client Secret** paste करें
4. **Redirect URL** copy करें (यह already वही होगा जो आपने Google में डाला)
5. **Save** करें

### 5. Environment Variables Setup

1. अपनी `.env` file में ये values add करें:

```bash
# Supabase (Dashboard → Settings → API से copy करें)
SUPABASE_URL=https://bvjxvzsivcnlveqaytas.supabase.co
SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
SUPABASE_SERVICE_ROLE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

# Application URL
BASE_URL=http://127.0.0.1:5000
```

### 6. Redirect URLs में Fix करें

Supabase में verify करें कि:

1. **Authentication** → **URL Configuration**
2. **Site URL**: `http://127.0.0.1:5000`
3. **Redirect URLs** add करें:
   ```
   http://127.0.0.1:5000/auth/callback
   http://localhost:5000/auth/callback
   ```
4. **Save** करें

---

## Testing

### OTP Flow Test:
1. Flask app run करें: `python run.py`
2. Browser में `http://127.0.0.1:5000` खोलें
3. **Sign In** click करें
4. Email enter करें
5. Gmail में 6-digit code आएगा
6. Code enter करके verify करें

### Google OAuth Test:
1. **Continue with Google** button click करें
2. Google account select करें
3. Permissions allow करें
4. Automatically dashboard पर redirect होना चाहिए

---

## Troubleshooting

### ❌ "Magic link" email आ रहा है OTP के बजाय
**Fix**: Step 3 फिर से check करें - **Enable email OTP** ON होना चाहिए

### ❌ "Token expired" error
**Reason**: OTP template में magic link भेज रहा है
**Fix**: Email template में `{{ .Token }}` होना चाहिए `{{ .ConfirmationURL }}` नहीं

### ❌ Google OAuth में "No authentication code received"
**Fix**: 
- `.env` में `BASE_URL=http://127.0.0.1:5000` add करें
- Supabase में redirect URL check करें
- Flask app restart करें

### ❌ "Invalid redirect URL"
**Fix**: Supabase → Authentication → URL Configuration में `http://127.0.0.1:5000/auth/callback` add करें

---

## Production Deployment (Vercel)

जब Vercel पर deploy करें तो:

1. Vercel Environment Variables में:
   ```
   BASE_URL=https://your-app.vercel.app
   ```
2. Supabase में redirect URL add करें:
   ```
   https://your-app.vercel.app/auth/callback
   ```
3. Google Cloud Console में भी यह redirect URL add करें

✅ **Done!** अब आपका authentication ready है!
