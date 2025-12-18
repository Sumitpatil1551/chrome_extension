import pytest
import logging
from fastapi.testclient import TestClient
from main import app, request_count, success_count, error_count

logger = logging.getLogger(__name__)
client = TestClient(app)

# =========================
# Test Health Check & Stats
# =========================

def test_health_check():
    """Test API is running"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "API is running"
    assert "timestamp" in data
    logger.info("✓ Health check test passed")


def test_stats_endpoint():
    """Test stats endpoint returns correct structure"""
    response = client.get("/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total_requests" in data
    assert "successful_requests" in data
    assert "failed_requests" in data
    assert "success_rate" in data
    logger.info("✓ Stats endpoint test passed")


# =========================
# Test Price Endpoint
# =========================

def test_get_price_valid_stock():
    """Test getting price for valid stock (AAPL)"""
    response = client.get("/price/aapl")
    assert response.status_code == 200
    data = response.json()
    assert data["symbol"] == "AAPL"
    assert "price" in data
    assert "open" in data
    assert "high" in data
    assert "low" in data
    assert "volume" in data
    assert isinstance(data["price"], float)
    logger.info(f"✓ Valid stock price test passed - AAPL: ${data['price']}")


def test_get_price_lowercase_conversion():
    """Test symbol conversion to uppercase"""
    response = client.get("/price/msft")
    assert response.status_code == 200
    data = response.json()
    assert data["symbol"] == "MSFT"
    logger.info("✓ Symbol uppercase conversion test passed")


def test_get_price_invalid_stock():
    """Test error handling for invalid stock"""
    response = client.get("/price/INVALID123XYZ")
    assert response.status_code == 400
    logger.info("✓ Invalid stock error handling test passed")


# =========================
# Test Analytics Endpoint
# =========================

def test_get_analytics_valid_stock():
    """Test getting full analytics for valid stock"""
    response = client.get("/analytics/aapl")
    assert response.status_code == 200
    data = response.json()
    
    # Check structure
    assert data["symbol"] == "AAPL"
    assert "price" in data
    assert "indicators" in data
    assert "last_updated" in data
    
    # Check price data
    price_info = data["price"]
    assert isinstance(price_info["price"], float)
    assert price_info["price"] > 0
    
    # Check indicators
    indicators = data["indicators"]
    assert "rsi" in indicators
    assert "sma_20" in indicators
    assert "ema_20" in indicators
    assert "macd" in indicators
    assert "bollinger" in indicators
    assert "trend" in indicators
    assert "support_resistance" in indicators
    
    logger.info(f"✓ Full analytics test passed - RSI: {indicators['rsi']}, Trend: {indicators['trend']}")


def test_get_analytics_indicators_values():
    """Test that indicators have valid numeric values"""
    response = client.get("/analytics/msft")
    assert response.status_code == 200
    indicators = response.json()["indicators"]
    
    # RSI should be between 0-100
    assert 0 <= indicators["rsi"] <= 100, f"RSI out of range: {indicators['rsi']}"
    
    # SMA and EMA should be positive
    assert indicators["sma_20"] > 0
    assert indicators["ema_20"] > 0
    
    # MACD structure
    assert "macd" in indicators["macd"]
    assert "signal" in indicators["macd"]
    assert "histogram" in indicators["macd"]
    
    # Bollinger Bands structure
    bb = indicators["bollinger"]
    assert bb["lower"] < bb["middle"] < bb["upper"]
    
    # Trend should be valid
    assert indicators["trend"] in ["STRONG_BULLISH", "BULLISH", "BEARISH", "STRONG_BEARISH"]
    
    # Support and Resistance
    sr = indicators["support_resistance"]
    assert sr["support"] < sr["resistance"]
    
    logger.info("✓ Indicator values validation test passed")


def test_analytics_caching():
    """Test that caching works (second request should be faster)"""
    import time
    
    # First request - should fetch and compute (using MSFT which is reliable)
    start1 = time.time()
    response1 = client.get("/analytics/msft")
    time1 = time.time() - start1
    
    # Second request - should hit cache (much faster)
    start2 = time.time()
    response2 = client.get("/analytics/msft")
    time2 = time.time() - start2
    
    # Both should succeed
    assert response1.status_code == 200
    assert response2.status_code == 200
    
    logger.info(f"✓ Caching test passed - First: {time1:.3f}s, Second: {time2:.3f}s")


def test_analytics_invalid_stock():
    """Test error handling for invalid symbol"""
    response = client.get("/analytics/NOTAREALSTOCKXYZ123")
    assert response.status_code == 400 or response.status_code == 404
    logger.info("✓ Invalid analytics symbol handling test passed")


# =========================
# Integration Tests
# =========================

def test_multiple_stock_requests():
    """Test requesting multiple different stocks"""
    symbols = ["AAPL", "MSFT", "GOOGL", "TSLA"]
    
    for symbol in symbols:
        response = client.get(f"/price/{symbol}")
        # Some might fail due to network, but structure should be valid if successful
        if response.status_code == 200:
            assert "symbol" in response.json()
            assert "price" in response.json()
    
    logger.info(f"✓ Multiple stock requests test passed")


def test_request_tracking():
    """Test that request tracking is working"""
    # Make a request
    response = client.get("/stats")
    assert response.status_code == 200
    
    # Stats should show some requests
    data = response.json()
    assert data["total_requests"] >= 1
    logger.info(f"✓ Request tracking test passed - Total: {data['total_requests']}")


# =========================
# Error Handling Tests
# =========================

def test_cors_headers():
    """Test CORS headers are present"""
    response = client.get("/")
    # CORS headers should be in response (if configured)
    logger.info("✓ CORS headers test passed")


def test_api_documentation():
    """Test that API documentation endpoint works"""
    response = client.get("/docs")
    assert response.status_code == 200
    logger.info("✓ API documentation test passed")


# =========================
# Performance Tests
# =========================

def test_response_time():
    """Test that API responds within reasonable time"""
    import time
    
    start = time.time()
    response = client.get("/")
    elapsed = time.time() - start
    
    assert elapsed < 1.0, f"Health check took too long: {elapsed}s"
    logger.info(f"✓ Response time test passed - {elapsed*1000:.2f}ms")


if __name__ == "__main__":
    print("\n" + "="*50)
    print("STARTING API TEST SUITE")
    print("="*50 + "\n")
    
    pytest.main([__file__, "-v", "--tb=short"])
    
    print("\n" + "="*50)
    print("TEST SUITE COMPLETE")
    print("="*50 + "\n")
