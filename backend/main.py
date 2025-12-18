
import logging
from datetime import datetime
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from services.stock_services import (
    get_stock_analytics,
    fetch_live_price
)

# =========================
# Logging Configuration
# =========================

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/api.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Realtime Stock Analytics API",
    description="Backend for Chrome Extension using yfinance",
    version="1.0.0"
)

# =========================
# Request Tracking Middleware
# =========================

request_count = 0
error_count = 0
success_count = 0

@app.middleware("http")
async def track_requests(request: Request, call_next):
    global request_count, success_count, error_count
    
    request_count += 1
    start_time = datetime.now()
    
    logger.info(f"[REQ #{request_count}] {request.method} {request.url.path}")
    
    try:
        response = await call_next(request)
        elapsed = (datetime.now() - start_time).total_seconds()
        
        if response.status_code < 400:
            success_count += 1
            logger.info(f"[REQ #{request_count}] SUCCESS - Status: {response.status_code} - Time: {elapsed:.3f}s")
        else:
            error_count += 1
            logger.warning(f"[REQ #{request_count}] ERROR - Status: {response.status_code} - Time: {elapsed:.3f}s")
        
        return response
    except Exception as e:
        error_count += 1
        elapsed = (datetime.now() - start_time).total_seconds()
        logger.error(f"[REQ #{request_count}] EXCEPTION - {str(e)} - Time: {elapsed:.3f}s")
        raise

# =========================
# CORS (Chrome Extension)
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict later if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Health Check
# =========================

@app.get("/")
def health_check():
    logger.info("Health check called")
    return {
        "status": "API is running",
        "timestamp": datetime.now().isoformat()
    }

# =========================
# Stats Endpoint
# =========================

@app.get("/stats")
def get_stats():
    logger.info("Stats requested")
    return {
        "total_requests": request_count,
        "successful_requests": success_count,
        "failed_requests": error_count,
        "success_rate": f"{(success_count/request_count*100):.2f}%" if request_count > 0 else "N/A",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/price/{symbol}")
def get_price(symbol: str):
    try:
        return fetch_live_price(symbol.upper())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# =========================
# Full Analytics Endpoint
# =========================

@app.get("/analytics/{symbol}")
def analytics(symbol: str):
    try:
        return get_stock_analytics(symbol.upper())
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

# =========================
# Entry Point
# =========================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
