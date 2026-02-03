# JD2Q - AI-Powered Interview Question Generator

Transform job descriptions into interview-ready questions using Google Gemini AI. Built with Flask, Supabase, and Python 3.11.

## Features

- 🔒 **Privacy First**: API keysencrypted with Fernet, Row-Level Security on all data
- ⚡ **Lightning Fast**: Generate 15+ questions in seconds
- 💰 **Cost Effective**: Bring your own Gemini API key, no subscriptions
- 📝 **Smart Questions**: Role-specific questions across multiple difficulty levels
- 💡 **Model Answers**: On-demand answer generation with expected signals
- 📊 **Export Options**: JSON, CSV, and PDF export

## Technology Stack

- **Backend**: Flask 3.0 (Python 3.11)
- **Database/Auth**: Supabase (Postgres + Auth + Storage)
- **AI**: Google Gemini API (gemini-1.5-flash)
- **Encryption**: cryptography (Fernet)
- **Templates**: Jinja2 + Tailwind CSS
- **Deployment**: Vercel (Python runtime)

## Quick Start

### Prerequisites

- Python 3.11+
- Supabase account ([create free](https://supabase.com))
- Gemini API key ([get free](https://aistudio.google.com/app/apikey))

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd JD2Q
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Supabase**
   - Create a new project at [supabase.com](https://supabase.com)
   - Enable Email OTP in Authentication > Providers
   - Enable Google OAuth in Authentication > Providers
   - Run SQL migrations in SQL Editor:
     - Execute `sql/01_create_tables.sql`
     - Execute `sql/02_rls_policies.sql`
   - Get your credentials from Settings > API

5. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add:
   ```env
   # Flask
   SECRET_KEY=<generate with: python -c "import secrets; print(secrets.token_hex(32))">
   
   # Supabase (from your Supabase project settings)
   SUPABASE_URL=https://your-project.supabase.co
   SUPABASE_ANON_KEY=your-anon-key
   SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
   
   # Encryption (generate with command below)
   FERNET_SECRET_KEY=<generate with: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())">
   
   # Optional: For testing
   GEMINI_API_KEY=your-test-gemini-key
   ```

6. **Run the application**
   ```bash
   python run.py
   ```
   
   Visit http://localhost:5000

## Deployment to Vercel

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel --prod
   ```

4. **Set environment variables in Vercel**
   - Go to your project settings in Vercel dashboard
   - Add all environment variables from `.env`
   - Redeploy if needed

## Usage

### 1. Sign Up / Sign In

- Use email OTP or Google OAuth
- Session managed via secure HttpOnly cookies

### 2. Add API Key

- Navigate to Profile > API Keys
- Add your Gemini API key
- Keys are encrypted before storage
- Track usage stats per key

### 3. Generate Questions

- Navigate to Generate
- Select an API key
- Paste job description (max 1500 words)
- Submit to generate questions

### 4. Review & Export

- View generated questions grouped by skill
- Generate model answers on-demand
- Export as JSON, CSV, or PDF

## API Endpoints

### Authentication
- `POST /auth/send-otp` - Send OTP email
- `POST /auth/verify-otp` - Verify OTP and login
- `GET /auth/google` - Initiate Google OAuth
- `GET /auth/callback` - OAuth callback handler
- `GET /auth/logout` - Logout

### Profile & API Keys
- `GET /profile` - View profile
- `GET /profile/keys` - List API keys
- `POST /profile/keys/add` - Add new API key
- `POST /profile/keys/<id>/delete` - Delete API key

### Generation
- `GET /generate` - Show JD input form
- `POST /generate/generate` - Generate questions (rate limited: 5/min)
- `GET /generate/results/<id>` - View results
- `POST /generate/answer/<question_id>` - Generate answer (AJAX)

### History & Export
- `GET /history` - List generation history
- `GET /history/<id>/export/json` - Export as JSON
- `GET /history/<id>/export/csv` - Export as CSV
- `GET /history/<id>/export/pdf` - Export as PDF

## Security Features

- **Encryption**: API keys encrypted with Fernet (AES-128-CBC)
- **RLS**: Row-Level Security on all Supabase tables
- **CSRF**: Protection on all forms
- **Headers**: CSP, HSTS, X-Frame-Options, X-Content-Type-Options
- **Rate Limiting**: 5 generations/minute, configurable
- **Secure Cookies**: HttpOnly, Secure, SameSite=Lax
- **OTP**: Max 5 attempts, 10-minute expiry

## Testing

Run tests with pytest:

```bash
# All tests
pytest

# With coverage
pytest --cov=app tests/

# Specific test file
pytest tests/test_security_service.py
```

## Project Structure

```
JD2Q/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── config.py            # Configuration classes
│   ├── extensions.py        # Flask extensions
│   ├── routes/              # Blueprint routes
│   │   ├── auth.py          # Authentication
│   │   ├── web.py           # Public pages
│   │   ├── profile.py       # Profile & API keys
│   │   ├── generation.py    # Question generation
│   │   └── history.py       # History & export
│   ├── services/            # Business logic
│   │   ├── ai_service.py    # Gemini API wrapper
│   │   ├── security_service.py  # Encryption & security
│   │   └── supabase_service.py  # Database operations
│   └── templates/           # Jinja2 templates
├── prompts/                 # AI prompt templates
│   ├── v1_structured.json   # Question generation
│   └── answer_template.json # Answer generation
├── sql/                     # Database migrations
│   ├── 01_create_tables.sql # Schema
│   └── 02_rls_policies.sql  # Security policies
├── tests/                   # Test files
├── run.py                   # Entry point
├── requirements.txt         # Dependencies
└── vercel.json             # Vercel config
```

## Environment Variables Reference

| Variable | Required | Description |
|----------|----------|-------------|
| `SECRET_KEY` | Yes | Flask secret key |
| `SUPABASE_URL` | Yes | Supabase project URL |
| `SUPABASE_ANON_KEY` | Yes | Supabase anonymous key |
| `SUPABASE_SERVICE_ROLE_KEY` | Yes | Supabase service role key |
| `FERNET_SECRET_KEY` | Yes | Fernet encryption key |
| `RATELIMIT_DEFAULT` | No | Rate limit (default: 5/minute) |
| `MAX_JD_WORDS` | No | Max JD word count (default: 1500) |
| `MIN_QUESTIONS` | No | Min questions (default: 15) |
| `GEMINI_API_KEY` | No | Test Gemini key (optional) |

## Troubleshooting

### "Module not found" errors
```bash
pip install -r requirements.txt --upgrade
```

### Database connection issues
- Verify `SUPABASE_URL` and keys in `.env`
- Ensure RLS policies are applied
- Check Supabase project status

### "Invalid API key" when adding Gemini key
- Verify key starts with `AIza...`
- Check quota at [Google AI Studio](https://aistudio.google.com)
- Ensure Gemini API is enabled

### Rate limit errors (429)
- Default is 5 requests/minute
- Adjust `RATELIMIT_DEFAULT` in `.env`
- Wait 60 seconds between requests

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Write tests for new features
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- Open a GitHub issue
- Check existing documentation
- Review Supabase and Gemini API docs

## Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Powered by [Google Gemini](https://ai.google.dev/)
- Database by [Supabase](https://supabase.com/)
- Deployed on [Vercel](https://vercel.com/)
