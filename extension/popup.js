const API_BASE = "http://localhost:8000";

// DOM Elements
const symbolInput = document.getElementById("symbolInput");
const fetchBtn = document.getElementById("fetchBtn");
const loading = document.getElementById("loading");
const error = document.getElementById("error");
const results = document.getElementById("results");

// Event Listeners
fetchBtn.addEventListener("click", analyzeStock);
symbolInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter") analyzeStock();
});

async function analyzeStock() {
  const symbol = symbolInput.value.trim().toUpperCase();
  
  if (!symbol) {
    showError("Please enter a stock symbol");
    return;
  }

  showLoading(true);
  hideError();
  hideResults();

  try {
    const response = await fetch(`${API_BASE}/analytics/${symbol}`);
    
    if (!response.ok) {
      throw new Error(`Failed to fetch data for ${symbol}. Server returned ${response.status}`);
    }

    const data = await response.json();
    displayResults(data);
    showResults();
  } catch (err) {
    showError(err.message);
  } finally {
    showLoading(false);
  }
}

function displayResults(data) {
  // Price
  const price = data.price.price;
  const high = data.price.high;
  const low = data.price.low;
  const volume = data.price.volume;
  
  document.getElementById("price").textContent = `$${price.toFixed(2)}`;
  document.getElementById("high").textContent = `$${high.toFixed(2)}`;
  document.getElementById("low").textContent = `$${low.toFixed(2)}`;
  document.getElementById("volume").textContent = `${(volume / 1000000).toFixed(1)}M`;

  // Indicators
  const indicators = data.indicators;
  
  const rsi = indicators.rsi;
  document.getElementById("rsi").textContent = rsi.toFixed(2);
  document.getElementById("rsi-status").textContent = 
    rsi > 70 ? "⚠️ Overbought" : rsi < 30 ? "🟢 Oversold" : "⚪ Neutral";

  const trend = indicators.trend;
  const trendEmoji = trend.includes("BULLISH") ? "📈" : "📉";
  document.getElementById("trend").textContent = trend.replace(/_/g, " ");
  document.getElementById("trend-emoji").textContent = trendEmoji;

  // Moving Averages
  document.getElementById("sma").textContent = `$${indicators.sma_20.toFixed(2)}`;
  document.getElementById("ema").textContent = `$${indicators.ema_20.toFixed(2)}`;

  // MACD
  const macd = indicators.macd;
  document.getElementById("macd-line").textContent = macd.macd.toFixed(4);
  document.getElementById("macd-signal").textContent = macd.signal.toFixed(4);
  document.getElementById("macd-histogram").textContent = macd.histogram.toFixed(4);

  // Bollinger Bands
  const bb = indicators.bollinger;
  document.getElementById("bb-upper").textContent = `$${bb.upper.toFixed(2)}`;
  document.getElementById("bb-middle").textContent = `$${bb.middle.toFixed(2)}`;
  document.getElementById("bb-lower").textContent = `$${bb.lower.toFixed(2)}`;

  // Support & Resistance
  const sr = indicators.support_resistance;
  document.getElementById("sr-support").textContent = `$${sr.support.toFixed(2)}`;
  document.getElementById("sr-resistance").textContent = `$${sr.resistance.toFixed(2)}`;

  // Timestamp
  document.getElementById("last-updated").textContent = new Date().toLocaleTimeString();
}

function showLoading(show) {
  document.getElementById("loading").classList.toggle("hidden", !show);
}

function showError(message) {
  error.textContent = message;
  error.classList.remove("hidden");
}

function hideError() {
  error.classList.add("hidden");
}

function showResults() {
  results.classList.remove("hidden");
}

function hideResults() {
  results.classList.add("hidden");
}

// Auto-load last searched symbol on popup open
window.addEventListener("load", () => {
  chrome.storage.local.get("lastSymbol", (result) => {
    if (result.lastSymbol) {
      symbolInput.value = result.lastSymbol;
    }
    symbolInput.focus();
  });
});

// Save symbol when searching
fetchBtn.addEventListener("click", () => {
  chrome.storage.local.set({ lastSymbol: symbolInput.value.toUpperCase() });
});
