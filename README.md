# 🔗 LinkedIn Scraper

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

LinkedIn profile and job scraping automation.

## ⚠️ Prerequisites

**Authentication Required** : LinkedIn Cookies

### How to Get Cookies

1. **Login to LinkedIn** on Chrome/Edge/Firefox
2. **Open Developer Tools** : F12 or Cmd+Option+I
3. **Application Tab** (Chrome) or **Storage** (Firefox)
4. **Cookies** → **https://www.linkedin.com**
5. **Copy values** :
   - `li_at` (main session cookie)
   - `JSESSIONID` (temporary session)

### Cookie Format

```
li_at=AQEDAT...; JSESSIONID=ajax:12...
```

## 🚀 Usage

### Scrape Profile
```bash
python3 scripts/profile.py \
  --url "https://linkedin.com/in/username" \
  --cookies "li_at=...;JSESSIONID=..." \
  --output profile.json
```

### Search Jobs
```bash
python3 scripts/jobs.py \
  --cookies "li_at=...;JSESSIONID=..." \
  --keywords "Automation Engineer" \
  --location "Remote" \
  --output jobs.json
```

## 🛡️ Security

- **Rate Limiting** : Max 20 requests/hour
- **Delays** : 2-5 seconds between requests
- **Short Session** : Cookies valid ~2-4 hours

## ⚠️ Disclaimer

- Respect LinkedIn ToS
- Personal use only
- Risk of ban if abused

## 👨‍💻 Auteur

**Matthieu de Villele** - Automation & AI Engineer
- Portfolio: [matthieudevillele.com](https://matthieudevillele.com)
- LinkedIn: [linkedin.com/in/matthieu-devillele](https://linkedin.com/in/matthieu-devillele)

---

*Part of the AI Automation Toolkit.*
