
import logging
import pandas as pd
import numpy as np

# =========================
# Logging
# =========================

logger = logging.getLogger(__name__)

# =========================
# Utility
# =========================

def _validate_series(series: pd.Series, min_len: int = 30):
    if series is None or series.empty:
        logger.error("Price series is empty")
        raise ValueError("Price series is empty")
    if len(series) < min_len:
        logger.error(f"Not enough data to calculate indicators. Need {min_len}, got {len(series)}")
        raise ValueError(f"Not enough data to calculate indicators")


# =========================
# Moving Averages
# =========================

def sma(series: pd.Series, window: int = 20) -> float:
    _validate_series(series, window)
    return round(series.rolling(window).mean().iloc[-1], 2)


def ema(series: pd.Series, window: int = 20) -> float:
    _validate_series(series, window)
    return round(series.ewm(span=window, adjust=False).mean().iloc[-1], 2)


# =========================
# RSI (Relative Strength Index)
# =========================

def rsi(series: pd.Series, window: int = 14) -> float:
    _validate_series(series, window + 1)

    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1 / window, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / window, adjust=False).mean()

    rs = avg_gain / avg_loss
    rsi_value = 100 - (100 / (1 + rs))

    return round(rsi_value.iloc[-1], 2)


# =========================
# MACD
# =========================

def macd(series: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9):
    _validate_series(series, slow + signal)

    ema_fast = series.ewm(span=fast, adjust=False).mean()
    ema_slow = series.ewm(span=slow, adjust=False).mean()

    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    histogram = macd_line - signal_line

    return {
        "macd": round(macd_line.iloc[-1], 4),
        "signal": round(signal_line.iloc[-1], 4),
        "histogram": round(histogram.iloc[-1], 4)
    }


# =========================
# Bollinger Bands
# =========================

def bollinger_bands(series: pd.Series, window: int = 20, std_dev: int = 2):
    _validate_series(series, window)

    sma_val = series.rolling(window).mean()
    std = series.rolling(window).std()

    upper = sma_val + (std * std_dev)
    lower = sma_val - (std * std_dev)

    return {
        "upper": round(upper.iloc[-1], 2),
        "middle": round(sma_val.iloc[-1], 2),
        "lower": round(lower.iloc[-1], 2)
    }


# =========================
# Trend Detection
# =========================

def trend_signal(series: pd.Series):
    _validate_series(series, 50)

    ema_20 = series.ewm(span=20, adjust=False).mean().iloc[-1]
    ema_50 = series.ewm(span=50, adjust=False).mean().iloc[-1]
    last_price = series.iloc[-1]

    if last_price > ema_20 > ema_50:
        return "STRONG_BULLISH"
    elif ema_20 > ema_50:
        return "BULLISH"
    elif last_price < ema_20 < ema_50:
        return "STRONG_BEARISH"
    else:
        return "BEARISH"


# =========================
# Support / Resistance
# =========================

def support_resistance(series: pd.Series, window: int = 20):
    _validate_series(series, window)

    support = series.rolling(window).min().iloc[-1]
    resistance = series.rolling(window).max().iloc[-1]

    return {
        "support": round(support, 2),
        "resistance": round(resistance, 2)
    }


# =========================
# Master Indicator Pack
# =========================

def calculate_all_indicators(close_prices: pd.Series):
    """
    Returns all indicators in one call (used by API)
    """
    logger.info("Calculating all indicators")
    try:
        result = {
            "rsi": rsi(close_prices),
            "sma_20": sma(close_prices, 20),
            "ema_20": ema(close_prices, 20),
            "macd": macd(close_prices),
            "bollinger": bollinger_bands(close_prices),
            "trend": trend_signal(close_prices),
            "support_resistance": support_resistance(close_prices)
        }
        logger.info("All indicators calculated successfully")
        return result
    except Exception as e:
        logger.error(f"Error calculating indicators: {str(e)}")
        raise
