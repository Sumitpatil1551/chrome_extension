const API_BASE = "https://chrome-extension-0ql8.onrender.com";

// DOM Elements (guarded)
const symbolInput = document.getElementById("symbolInput");
const fetchBtn = document.getElementById("fetchBtn");
const loadingEl = document.getElementById("loading");
const errorEl = document.getElementById("error");
const resultsEl = document.getElementById("results");

if (!symbolInput || !fetchBtn) {
  console.error('popup: missing required DOM elements');
}

fetchBtn && fetchBtn.addEventListener("click", analyzeStock);
symbolInput && symbolInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter") analyzeStock();
});

function showLoading(show) {
  loadingEl && loadingEl.classList.toggle("hidden", !show);
}

function showError(message) {
  if (!errorEl) return;
  errorEl.textContent = message;
  errorEl.classList.remove("hidden");
}

function hideError() {
  errorEl && errorEl.classList.add("hidden");
}

function showResults() {
  resultsEl && resultsEl.classList.remove("hidden");
}

function hideResults() {
  resultsEl && resultsEl.classList.add("hidden");
}

async function analyzeStock() {
  const symbol = (symbolInput && symbolInput.value || '').trim().toUpperCase();
  if (!symbol) {
    showError("Please enter a stock symbol");
    return;
  }

  showLoading(true);
  hideError();
  hideResults();

  try {
    const resp = await fetch(`${API_BASE}/analytics/${encodeURIComponent(symbol)}`);
    if (!resp.ok) {
      const text = await resp.text().catch(() => '');
      throw new Error(`Server returned ${resp.status}${text ? ': '+text : ''}`);
    }

    const data = await resp.json().catch(() => null);
    if (!data) throw new Error('Invalid JSON from server');

    displayResultsSafe(data);
    showResults();
    // persist last symbol
    try { chrome && chrome.storage && chrome.storage.local && chrome.storage.local.set({ lastSymbol: symbol }); } catch(e){}
  } catch (err) {
    showError(err && err.message ? err.message : String(err));
  } finally {
    showLoading(false);
  }
}

function safeNumber(v, decimals=2) {
  const n = Number(v);
  return Number.isFinite(n) ? n.toFixed(decimals) : '—';
}

function displayResultsSafe(data) {
  // Price block
  const priceObj = data && data.price ? data.price : {};
  const price = priceObj.price;
  const high = priceObj.high;
  const low = priceObj.low;
  const volume = priceObj.volume;

  const setText = (id, txt) => {
    const el = document.getElementById(id);
    if (el) el.textContent = txt;
  };

  setText('price', Number.isFinite(Number(price)) ? `$${Number(price).toFixed(2)}` : '—');
  setText('high', Number.isFinite(Number(high)) ? `$${Number(high).toFixed(2)}` : '—');
  setText('low', Number.isFinite(Number(low)) ? `$${Number(low).toFixed(2)}` : '—');
  setText('volume', Number.isFinite(Number(volume)) ? `${(Number(volume)/1_000_000).toFixed(1)}M` : '—');

  // Indicators
  const indicators = data && data.indicators ? data.indicators : {};
  const rsi = Number(indicators.rsi);
  setText('rsi', Number.isFinite(rsi) ? rsi.toFixed(2) : '—');
  const rsiStatus = Number.isFinite(rsi) ? (rsi > 70 ? '⚠️ Overbought' : (rsi < 30 ? '🟢 Oversold' : '⚪ Neutral')) : '—';
  setText('rsi-status', rsiStatus);

  const trend = indicators.trend || '';
  const trendEmoji = trend.includes('BULLISH') ? '📈' : (trend.includes('BEARISH') ? '📉' : '');
  setText('trend', trend ? trend.replace(/_/g, ' ') : '—');
  setText('trend-emoji', trendEmoji);

  setText('sma', indicators.sma_20 ? `$${Number(indicators.sma_20).toFixed(2)}` : '—');
  setText('ema', indicators.ema_20 ? `$${Number(indicators.ema_20).toFixed(2)}` : '—');

  const macd = indicators.macd || {};
  setText('macd-line', Number.isFinite(Number(macd.macd)) ? Number(macd.macd).toFixed(4) : '—');
  setText('macd-signal', Number.isFinite(Number(macd.signal)) ? Number(macd.signal).toFixed(4) : '—');
  setText('macd-histogram', Number.isFinite(Number(macd.histogram)) ? Number(macd.histogram).toFixed(4) : '—');

  const bb = indicators.bollinger || {};
  setText('bb-upper', bb.upper ? `$${Number(bb.upper).toFixed(2)}` : '—');
  setText('bb-middle', bb.middle ? `$${Number(bb.middle).toFixed(2)}` : '—');
  setText('bb-lower', bb.lower ? `$${Number(bb.lower).toFixed(2)}` : '—');

  const sr = indicators.support_resistance || {};
  setText('sr-support', sr.support ? `$${Number(sr.support).toFixed(2)}` : '—');
  setText('sr-resistance', sr.resistance ? `$${Number(sr.resistance).toFixed(2)}` : '—');

  setText('last-updated', new Date().toLocaleTimeString());
}

// Auto-load last searched symbol on popup open (safe)
window.addEventListener('load', () => {
  try {
    chrome && chrome.storage && chrome.storage.local && chrome.storage.local.get('lastSymbol', (result) => {
      if (result && result.lastSymbol && symbolInput) {
        symbolInput.value = result.lastSymbol;
      }
      symbolInput && symbolInput.focus();
    });
  } catch (e) {
    // not critical in non-extension environment
    symbolInput && symbolInput.focus();
  }
});
