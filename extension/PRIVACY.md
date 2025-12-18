# Privacy Policy

**Last Updated:** December 18, 2024

## Overview

The Stock Analytics Chrome Extension ("Extension") is designed with privacy as a core principle. We collect minimal data and are transparent about how it's used.

## What We Collect

### Information We DO NOT Collect
- ❌ Personal identifying information (name, email, phone)
- ❌ Browsing history outside of extension use
- ❌ Cookies or tracking pixels
- ❌ Keystroke logs or sensitive personal data
- ❌ Location data
- ❌ Device identifiers beyond Chrome

### Information We DO Collect (Locally Only)
- ✅ **Last searched stock symbol** - Stored in your browser's local storage to remember your search
- ✅ **User preferences** - Theme settings, API preferences (all stored locally)
- ✅ **Stock queries** - Only to communicate with the backend API

## Data Usage

### Local Storage
All data is stored **locally on your device** in Chrome's storage:
- Browser storage is never synced to cloud services
- Data persists between sessions for convenience
- You can clear it anytime via Chrome settings

### API Communication
When you search for a stock:
1. The symbol is sent to your configured API server
2. The server fetches data from Yahoo Finance
3. Results are returned to the extension
4. **No data is retained on our servers** (if using localhost)

### Third-Party Services
The extension communicates with:
- **Yahoo Finance API** - For stock data (privacy governed by Yahoo)
- **Your Backend API** - For analytics (you control this)

## Permissions Explained

| Permission | Purpose | Why Needed |
|-----------|---------|-----------|
| `storage` | Save search history | Remember your last stock search |
| `activeTab` | Detect active tab | Future feature support |
| `host_permissions` | Connect to API | Fetch stock data |

## Your Control

You have full control over your data:

### Access
- Click extension icon → Data is in your browser's local storage
- Chrome DevTools (F12) → Application → Local Storage

### Delete
- Clear browser data (Settings → Privacy → Clear browsing data)
- Uninstall the extension
- Chrome automatically removes extension data

### Manage
- Disable the extension anytime from `chrome://extensions/`
- No syncing to Google accounts by default
- No automatic updates sent

## Open Source

The extension's code is open source. You can:
- Review the full source code
- Run it locally without any tracking
- Modify it for your needs
- Host your own backend

## Data Security

- All communication with API uses HTTPS (in production)
- No credentials stored in extension
- No authentication tokens logged
- Local storage is isolated per browser profile

## Backend Privacy

If you're running the backend locally or on your own server:
- You control all data
- You decide what to log
- You decide retention policies
- Your API logs are your responsibility

## Changes to This Policy

We may update this privacy policy. You'll be notified if:
- Major changes occur
- Your privacy is affected
- Legal requirements change

## Contact

For privacy concerns:
- GitHub Issues: [Report here](https://github.com/yourusername/stock-analytics)
- Email: support@yourdomain.com

## Compliance

This extension complies with:
- Google Chrome Web Store policies
- GDPR (General Data Protection Regulation)
- CCPA (California Consumer Privacy Act)
- EU ePrivacy Directive

Since we don't collect personal data, most privacy regulations don't apply.

## FAQ

**Q: Does this extension track me?**  
A: No. We don't track users, browsing activity, or send analytics.

**Q: Is my stock portfolio data shared?**  
A: No. Data never leaves your device unless sent to your configured API.

**Q: What if I use a public/shared API?**  
A: Then that API may log your queries (not our extension's responsibility).

**Q: Can Google see my stock searches?**  
A: No. Chrome extensions run in isolated contexts. Only your API server sees queries.

**Q: What happens when I uninstall?**  
A: All local data is automatically deleted by Chrome.

---

**Version:** 1.0.0  
Stock Analytics Team
