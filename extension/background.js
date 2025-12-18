// Background Service Worker for Chrome Extension v3
// Handles API communication and caching

const API_BASE = chrome.runtime.getURL('') ? 'http://localhost:8000' : 'https://api.stockanalytics.io';

// Initialize
chrome.runtime.onInstalled.addListener(() => {
  console.log('[Stock Analytics] Extension installed');
  // Set default API URL
  chrome.storage.local.set({
    apiUrl: API_BASE,
    theme: 'light'
  });
});

// Listen for messages from popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'getAnalytics') {
    fetchAnalytics(request.symbol)
      .then(data => sendResponse({ success: true, data }))
      .catch(error => sendResponse({ success: false, error: error.message }));
    return true; // Will respond asynchronously
  }
  
  if (request.action === 'getPrice') {
    fetchPrice(request.symbol)
      .then(data => sendResponse({ success: true, data }))
      .catch(error => sendResponse({ success: false, error: error.message }));
    return true;
  }
});

async function fetchAnalytics(symbol) {
  const apiUrl = await getApiUrl();
  const response = await fetch(`${apiUrl}/analytics/${symbol.toUpperCase()}`);
  
  if (!response.ok) {
    throw new Error(`Failed to fetch analytics for ${symbol}`);
  }
  
  return response.json();
}

async function fetchPrice(symbol) {
  const apiUrl = await getApiUrl();
  const response = await fetch(`${apiUrl}/price/${symbol.toUpperCase()}`);
  
  if (!response.ok) {
    throw new Error(`Failed to fetch price for ${symbol}`);
  }
  
  return response.json();
}

async function getApiUrl() {
  return new Promise((resolve) => {
    chrome.storage.local.get(['apiUrl'], (result) => {
      resolve(result.apiUrl || API_BASE);
    });
  });
}

// Set icon badge for status
chrome.runtime.onStartup.addListener(() => {
  console.log('[Stock Analytics] Extension started');
});
