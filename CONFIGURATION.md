# Extension Configuration

This file explains how to configure the extension for different environments.

## API URL Configuration

### Development (Localhost)
Edit `popup.js` and `background.js`:
```javascript
const API_BASE = "http://localhost:8000";
```

Then run the backend:
```bash
cd backend
python -m uvicorn main:app --reload
```

### Production (Cloud Deployed)
Update the URL in both files:
```javascript
const API_BASE = "https://your-api-domain.com";
```

Replace `your-api-domain.com` with your actual deployed API URL.

## CORS Configuration

If your extension URL differs from API URL, ensure CORS is enabled in `backend/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["chrome-extension://YOUR_EXTENSION_ID"],  # Specific extension only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

To find your extension ID:
1. Go to `chrome://extensions/`
2. Enable Developer mode
3. Look for "ID:" field

## Environment Variables (Optional)

Create a `.env` file in the `backend/` folder:

```
API_PORT=8000
API_HOST=0.0.0.0
LOG_LEVEL=INFO
CACHE_TTL=60
YFINANCE_TIMEOUT=10
```

Update `backend/main.py` to use:
```python
import os
from dotenv import load_dotenv

load_dotenv()
api_port = int(os.getenv("API_PORT", 8000))
```

## Deploying to Production

### Option 1: Heroku (Free/Paid)

1. Create Heroku account
2. Install Heroku CLI
3. In backend folder:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```
4. Update extension: `const API_BASE = "https://your-app-name.herokuapp.com"`

### Option 2: AWS Lambda + API Gateway

1. Package backend with Zappa
2. Deploy: `zappa deploy production`
3. Get API URL from CloudFormation stack
4. Update extension config

### Option 3: Self-Hosted (VPS/Server)

1. SSH into server
2. Clone repository
3. Install dependencies: `pip install -r requirements.txt`
4. Run with Gunicorn:
   ```bash
   gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
   ```
5. Use Nginx as reverse proxy
6. Enable HTTPS with Let's Encrypt
7. Update extension: `const API_BASE = "https://your-server.com"`

## Testing Configuration

### Local Testing
- Backend: `http://localhost:8000`
- Extension: Load unpacked from `extension/` folder
- Tests: `python -m pytest test_api.py -v`

### Production Testing
- Use production API URL
- Test from real Chrome Web Store
- Monitor logs: `backend/logs/api.log`

## Rollback

If something breaks:
1. Check logs: `backend/logs/api.log`
2. Revert API URL in extension
3. Restart backend
4. Clear extension storage (F12 → Application → Storage → Clear Site Data)

## Rate Limiting

Yahoo Finance has rate limits. Adjust caching:

In `backend/services/stock_services.py`:
```python
CACHE_TTL = 300  # Increase to 5 minutes
```

## Monitoring

### View Real-time Stats
Open: `backend/monitoring_dashboard.html`
- Request counts
- Success rates
- Error tracking

### View Logs
```bash
tail -f backend/logs/api.log
```

## Troubleshooting Configuration

**Extension can't reach API:**
- Check if backend is running
- Verify API_BASE URL is correct
- Check firewall/network settings
- Enable CORS if needed

**CORS errors:**
- Update manifest.json with correct host_permissions
- Whitelist extension URL in backend CORS

**Slow performance:**
- Increase CACHE_TTL
- Check network latency
- Monitor rate limits with Yahoo Finance

---

Need help? Check the main [README.md](README.md)
