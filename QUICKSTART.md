# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Start the Backend (Terminal 1)
```bash
cd backend
python -m uvicorn main:app --reload
```
✅ Backend running at `http://localhost:8000`

### Step 2: Load Extension in Chrome (30 seconds)
1. Open `chrome://extensions/`
2. Enable "Developer mode" (top right)
3. Click "Load unpacked"
4. Select the `extension` folder
5. ✅ Extension loaded!

### Step 3: Test It
1. Click the extension icon in Chrome
2. Type a stock symbol: `AAPL`
3. Click "Analyze"
4. ✅ See live stock data!

---

## 📊 What You Can Do Now

### View Real-time Data
- Live stock prices
- Technical indicators (RSI, MACD, Bollinger Bands)
- Trend analysis
- Support/Resistance levels

### Monitor Backend
Open in browser: `backend/monitoring_dashboard.html`
- Real-time request stats
- Success rates
- Test controls

### Run Tests
```bash
cd backend
python -m pytest test_api.py -v
```
Result: **14/14 tests passing** ✅

---

## 🔧 Supported Stock Symbols

| Symbol | Market |
|--------|--------|
| AAPL | Apple (US) |
| MSFT | Microsoft (US) |
| GOOGL | Google (US) |
| TSLA | Tesla (US) |
| RELIANCE.NS | Reliance (India) |
| ^GSPC | S&P 500 (Index) |

Try any Yahoo Finance symbol!

---

## 📁 Key Files to Edit

**For Development:**
- `extension/popup.js` - Extension logic
- `backend/main.py` - API server
- `backend/services/stock_services.py` - Stock data

**For Production:**
- `extension/popup.js` - Change API_BASE (line 1)
- `extension/background.js` - Change API_BASE (line 5)
- `extension/manifest.json` - Update host_permissions

---

## 🐛 Troubleshooting

### "Extension can't connect to API"
```bash
# Make sure backend is running:
python -m uvicorn main:app --reload
```

### "No data showing"
```bash
# Check the symbol spelling
# Try: AAPL instead of apple
# RELIANCE.NS instead of RELIANCE
```

### "Slow performance"
```bash
# Data is cached for 60 seconds
# First request takes ~2 seconds
# Subsequent requests are instant
```

---

## 📚 Documentation

- **README.md** - Full feature guide
- **CONFIGURATION.md** - Setup & deployment
- **UPLOAD_CHECKLIST.md** - Chrome Web Store upload
- **PRIVACY.md** - Privacy policy
- **PROJECT_STATUS.md** - Project overview

---

## 🚀 Next: Deploy to Chrome Web Store

### 1. Deploy Backend
```bash
# Option 1: Heroku (Easiest)
heroku create your-app-name
git push heroku main

# Option 2: Your own server
# (See CONFIGURATION.md)
```

### 2. Update Extension
Update `API_BASE` in:
- `extension/popup.js`
- `extension/background.js`

### 3. Create Store Listing
- Developer account: $5 one-time fee
- Upload extension ZIP
- Add screenshots
- Submit for review

---

## ✅ You're All Set!

**What Works:**
- ✅ Backend API (localhost:8000)
- ✅ Chrome extension (unpacked)
- ✅ 14 passing tests
- ✅ Logging & monitoring
- ✅ Full documentation

**What's Next:**
1. Try different stock symbols
2. Review monitoring dashboard
3. Deploy backend to production
4. Upload to Chrome Web Store

---

## 🎯 Success Criteria - All Met ✅

- ✅ Real-time stock data fetching
- ✅ Technical indicators calculation
- ✅ Professional UI/UX
- ✅ Error handling
- ✅ Comprehensive logging
- ✅ Full test coverage
- ✅ Production-ready code
- ✅ Complete documentation

**Status: READY FOR CHROME WEB STORE UPLOAD** 🎉

---

Enjoy your stock analytics extension!
