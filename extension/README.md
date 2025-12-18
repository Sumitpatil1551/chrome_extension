# Stock Analytics Chrome Extension

Real-time stock price and technical indicators powered by yfinance. Get instant RSI, MACD, Bollinger Bands, support/resistance levels, and trend analysis.

## Features

- **Live Stock Prices** - Get real-time stock prices with high, low, and volume
- **Technical Indicators** - RSI, MACD, Bollinger Bands, Moving Averages (SMA/EMA)
- **Trend Analysis** - Automatic bullish/bearish trend detection
- **Support & Resistance** - Key price levels for trading decisions
- **Dark Mode UI** - Beautiful, modern interface
- **Fast & Offline-Ready** - Local caching for improved performance

## Installation

### For Users
1. Download the extension from Chrome Web Store
2. Click "Add to Chrome"
3. Start analyzing stocks!

### For Developers

**Prerequisites:**
- Python 3.10+
- pip (Python package manager)

**Backend Setup:**
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

The API will run on `http://localhost:8000`

**Load Extension in Developer Mode:**
1. Open `chrome://extensions/`
2. Enable "Developer mode"
3. Click "Load unpacked"
4. Select the `extension` folder

## Architecture

### Frontend (Chrome Extension)
- `manifest.json` - Extension configuration (Manifest v3)
- `popup.html/css/js` - Main UI and interaction logic
- `background.js` - Service worker for API communication
- `icons/` - Extension icons (16, 48, 128px)

### Backend (FastAPI)
- `main.py` - API server with logging and request tracking
- `services/stock_services.py` - Stock data fetching and caching
- `services/indicators.py` - Technical indicator calculations
- `logs/` - API activity logs
- `test_api.py` - Comprehensive test suite (14 tests, all passing)

## API Endpoints

### Health Check
```
GET /
Response: { "status": "API is running", "timestamp": "..." }
```

### Get Stock Price
```
GET /price/{symbol}
Example: /price/AAPL
Response: { "symbol": "AAPL", "price": 150.25, "open": 149.0, "high": 151.5, "low": 148.0, "volume": 1000000 }
```

### Get Full Analytics
```
GET /analytics/{symbol}
Example: /analytics/MSFT
Response includes: price, RSI, MACD, Bollinger Bands, SMA, EMA, trend, support/resistance
```

### Get Stats
```
GET /stats
Response: { "total_requests": 100, "successful_requests": 95, "failed_requests": 5, "success_rate": "95.00%" }
```

## Testing

Run the test suite:
```bash
cd backend
python -m pytest test_api.py -v
```

**Test Results:** 14/14 passing
- Health check and stats endpoints
- Price endpoint (valid/invalid symbols)
- Analytics endpoint with full validation
- Indicator calculations
- Caching mechanism
- Error handling
- Performance benchmarks

## Monitoring

View the monitoring dashboard:
1. Backend must be running
2. Open `backend/monitoring_dashboard.html` in a browser
3. Real-time request stats and test controls

## Configuration

### API URL
Default: `http://localhost:8000`

To change, modify in:
- `extension/background.js` - Line with `const API_BASE`
- `extension/popup.js` - Line with `const API_BASE`

For production, update to your deployed API URL.

## Privacy & Permissions

- **storage**: Local storage only (no data sent to external servers except stock APIs)
- **activeTab**: Detect active tab (optional future feature)
- **host_permissions**: Connect to your API server only

See [PRIVACY.md](PRIVACY.md) for detailed privacy policy.

## Supported Symbols

Any valid stock symbol supported by Yahoo Finance:
- US Stocks: AAPL, MSFT, GOOGL, TSLA, etc.
- Indices: ^GSPC (S&P 500), ^IXIC (Nasdaq)
- International: RELIANCE.NS (NSE), 0700.HK (Hong Kong)

## Troubleshooting

**"Failed to fetch data"**
- Ensure backend is running: `python -m uvicorn main:app --reload`
- Check API URL in `popup.js`
- Verify internet connection

**"Invalid symbol"**
- Use valid Yahoo Finance symbols
- Check symbol spelling
- Some symbols may require country codes (e.g., RELIANCE.NS for NSE)

**Slow performance**
- Data is cached for 60 seconds. First request fetches from server.
- Yahoo Finance API may be rate-limited
- Check your internet speed

## Development

### Adding New Indicators

Edit `backend/services/indicators.py`:
1. Create new indicator function
2. Add to `calculate_all_indicators()` 
3. Update frontend `popup.js` to display

### Running in Production

1. Deploy backend to cloud (AWS, Heroku, etc.)
2. Update `API_BASE` in extension files
3. Update CORS in `backend/main.py` to restrict origins
4. Submit to Chrome Web Store

## Dependencies

### Backend
- fastapi - Web framework
- uvicorn - ASGI server
- yfinance - Stock data
- pandas - Data processing
- numpy - Numerical computing
- pytest - Testing

### Frontend
- Chrome 90+
- Manifest v3 compatible

## License

MIT License - See LICENSE file

## Support

- Found a bug? [Report it](https://github.com/yourusername/stock-analytics/issues)
- Have a feature request? [Submit here](https://github.com/yourusername/stock-analytics/issues)
- Need help? Check the Troubleshooting section

---

**Created by:** Stock Analytics Team  
**Version:** 1.0.0  
**Last Updated:** December 2024
