
import logging
import yfinance as yf
import pandas as pd
import time
from typing import Dict
from services.indicators import calculate_all_indicators

# =========================
# Logging
# =========================

logger = logging.getLogger(__name__)

# =========================
# Simple In-Memory Cache
# =========================

CACHE = {}
CACHE_TTL = 60  # seconds


def _is_cache_valid(symbol: str) -> bool:
    if symbol not in CACHE:
        logger.debug(f"Cache miss for {symbol}")
        return False
    is_valid = (time.time() - CACHE[symbol]["timestamp"]) < CACHE_TTL
    if is_valid:
        logger.debug(f"Cache hit for {symbol}")
    else:
        logger.debug(f"Cache expired for {symbol}")
    return is_valid


# =========================
# Fetch Stock Data
# =========================

def fetch_stock_history(symbol: str, period: str = "6mo") -> pd.DataFrame:
    """
    Fetch historical OHLC data from Yahoo Finance
    """
    logger.info(f"Fetching stock history for {symbol} (period: {period})")
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period)

        if df.empty:
            logger.error(f"Invalid or unsupported stock symbol: {symbol}")
            raise ValueError(f"Invalid or unsupported stock symbol: {symbol}")

        logger.info(f"Successfully fetched {len(df)} records for {symbol}")
        return df
    except Exception as e:
        logger.error(f"Error fetching history for {symbol}: {str(e)}")
        raise


def fetch_live_price(symbol: str) -> Dict:
    """
    Fetch latest stock price info
    """
    logger.info(f"Fetching live price for {symbol}")
    try:
        ticker = yf.Ticker(symbol)
        data = ticker.history(period="1d")

        if data.empty:
            logger.warning(f"No live data available for {symbol}")
            raise ValueError(f"No live data available for {symbol}")

        last = data.iloc[-1]
        
        price_data = {
            "symbol": symbol,
            "price": round(float(last["Close"]), 2),
            "open": round(float(last["Open"]), 2),
            "high": round(float(last["High"]), 2),
            "low": round(float(last["Low"]), 2),
            "volume": int(last["Volume"])
        }
        
        logger.info(f"Live price for {symbol}: ${price_data['price']}")
        return price_data
    except Exception as e:
        logger.error(f"Error fetching live price for {symbol}: {str(e)}")
        raise


# =========================
# Main Analytics Function
# =========================

def get_stock_analytics(symbol: str) -> Dict:
    """
    Returns price + indicators (cached)
    """
    symbol = symbol.upper()
    logger.info(f"Analytics requested for {symbol}")

    if _is_cache_valid(symbol):
        logger.info(f"Returning cached analytics for {symbol}")
        return CACHE[symbol]["data"]

    logger.info(f"Computing fresh analytics for {symbol}")
    
    # Fetch historical data
    df = fetch_stock_history(symbol)
    close_prices = df["Close"]

    # Calculate indicators
    logger.debug(f"Calculating indicators for {symbol}")
    indicators = calculate_all_indicators(close_prices)

    # Live price
    price_info = fetch_live_price(symbol)

    response = {
        "symbol": symbol,
        "price": price_info,
        "indicators": indicators,
        "last_updated": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    # Cache result
    CACHE[symbol] = {
        "data": response,
        "timestamp": time.time()
    }
    
    logger.info(f"Analytics for {symbol} cached successfully")
    return response
