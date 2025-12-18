# Chrome Web Store Upload Checklist

## ✅ COMPLETED - Ready for Upload

### Extension Files
- ✅ manifest.json (v3 compliant)
- ✅ popup.html (enhanced UI)
- ✅ popup.css (professional styling)
- ✅ popup.js (full functionality)
- ✅ background.js (service worker)
- ✅ icons/icon16.png
- ✅ icons/icon48.png
- ✅ icons/icon128.png

### Documentation
- ✅ README.md (comprehensive guide)
- ✅ PRIVACY.md (privacy policy for store)
- ✅ CONFIGURATION.md (deployment guide)

### Backend
- ✅ FastAPI server with logging
- ✅ 14/14 tests passing
- ✅ Monitoring dashboard
- ✅ Production-ready code

---

## ⚠️ BEFORE UPLOADING TO CHROME WEB STORE

### 1. Update Hard-coded URLs
In `extension/popup.js` (Line 1):
```javascript
// Change from localhost:
const API_BASE = "http://localhost:8000";

// To your production URL:
const API_BASE = "https://your-api-server.com";
```

In `extension/background.js` (Line 5):
```javascript
const API_BASE = chrome.runtime.getURL('') ? 'http://localhost:8000' : 'https://your-api-server.com';
```

### 2. Update manifest.json host_permissions
Change from localhost to production domain:
```json
"host_permissions": [
  "https://your-api-server.com/*"
],
```

### 3. Deploy Backend
Choose one option:
- **Heroku** (Easiest, free tier available)
- **AWS** (More control, pricing)
- **Self-hosted** (Full control, maintenance)

See `CONFIGURATION.md` for detailed deployment instructions.

### 4. Create Developer Account
1. Go to [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole)
2. Pay $5 one-time registration fee
3. Verify email

### 5. Create Store Listing
In Developer Dashboard:
- **Item Name:** Realtime Stock Analytics
- **Short Description:** Live stock prices and technical indicators (max 132 chars)
- **Detailed Description:** (Use content from README.md)
- **Category:** Productivity
- **Icon:** Use icons/icon128.png
- **Screenshot 1:** Create a screenshot showing the popup UI
- **Screenshot 2:** Show it analyzing a stock
- **Privacy Policy:** Link to or paste PRIVACY.md content

### 6. Package Extension
```bash
# Create ZIP file (from project root)
cd extension
7z a ../stock-analytics-extension.zip *
```

Or manually:
1. Right-click `extension` folder
2. "Send to" → "Compressed (zipped) folder"
3. Rename to `stock-analytics-extension.zip`

### 7. Upload to Store
1. Developer Dashboard → Add new item
2. Upload the ZIP file
3. Fill in all required fields
4. Submit for review

### 8. Review Process
- Timeline: 1-3 days (usually)
- Google reviews for:
  - Manifest compliance
  - Permissions usage
  - Privacy policy
  - No malicious code
  - HTTPS compliance

---

## 📋 Checklist Before Hitting "Submit"

- [ ] Backend deployed to production URL
- [ ] API endpoints tested and working
- [ ] Extension API_BASE updated to production URL
- [ ] manifest.json host_permissions updated
- [ ] All icons present (16, 48, 128px)
- [ ] README.md polished
- [ ] PRIVACY.md complete
- [ ] No console errors in popup
- [ ] Tested in incognito mode
- [ ] Developer account created
- [ ] ZIP file created and tested
- [ ] Screenshots created (2 min required)
- [ ] Description written (200+ chars recommended)

---

## 🚀 After Store Approval

### Monitor Performance
- View stats at: `chrome://webstore/detail/{EXTENSION_ID}`
- Monitor user reviews
- Check crash reports

### Update Manifest Version
When making updates:
1. Bump version in manifest.json: `"version": "1.0.1"`
2. Update backend if needed
3. Create new ZIP
4. Upload updated extension

### Respond to Reviews
- Read user feedback
- Fix reported issues
- Push updates

---

## 📊 Expected Store Listing

**Name:** Realtime Stock Analytics  
**Price:** Free  
**Users:** Growing with each update  
**Rating:** (Will appear after first 5 reviews)  
**Version:** 1.0.0  
**Size:** ~500KB  

---

## 🔗 Useful Links

- [Chrome Web Store](https://chrome.google.com/webstore)
- [Developer Dashboard](https://chrome.google.com/webstore/devconsole)
- [Publishing Guidelines](https://developer.chrome.com/docs/webstore/publish/)
- [Extension Manifest v3 Docs](https://developer.chrome.com/docs/extensions/mv3/)

---

## ❓ Common Issues

**"Extension rejected for privacy policy"**
- Add full privacy policy link or text
- Make sure privacy.md is linked

**"Manifest permission issues"**
- Check all required permissions are declared
- Only request permissions you use

**"CORS errors after upload"**
- Whitelist extension ID in backend CORS
- Format: `chrome-extension://YOUR_EXTENSION_ID`

**"API connection fails"**
- Verify production URL is correct
- Check HTTPS is enabled
- Ensure backend is running

---

**Ready to upload?** Follow the checklist above and you're good to go! 🎉
