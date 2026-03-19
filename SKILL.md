---
name: linkedin-scraper
description: LinkedIn profile and job scraping automation. Extract profile data, job listings, recruiter messages, and company information. Requires authentication via cookies. Use for job search automation, profile optimization, and networking analysis.
---

# 🔗 LinkedIn Scraper

Scraping automatisé de LinkedIn pour recherche d'emploi et optimisation de profil.

## ⚠️ Prérequis

**Authentification requise** : Cookies LinkedIn

### Comment obtenir les cookies

1. **Se connecter à LinkedIn** sur Chrome/Edge/Firefox
2. **Ouvrir les outils développeur** : F12 ou Cmd+Option+I
3. **Onglet Application** (Chrome) ou **Stockage** (Firefox)
4. **Cookies** → **https://www.linkedin.com**
5. **Copier les valeurs** :
   - `li_at` (cookie de session principale)
   - `JSESSIONID` (cookie de session temporaire)

### Format des cookies

```
li_at=AQEDAT...; JSESSIONID=ajax:12...
```

## 🎯 Fonctionnalités

### 1. Extraction Profil
- Informations personnelles
- Expériences professionnelles
- Formation
- Compétences
- Recommandations

### 2. Recherche d'Emploi
- Scraping offres LinkedIn Jobs
- Filtres : localisation, expérience, type
- Extraction détails : description, salaire, recruteur

### 3. Messagerie
- Lecture messages recruteurs
- Détection nouvelles opportunités
- Suivi conversations

### 4. Réseau
- Extraction connexions
- Analyse entreprises
- Suggestions de contacts

## 🚀 Utilisation

### Scraper son propre profil
```bash
python3 scripts/profile.py \
  --cookies "li_at=...;JSESSIONID=..." \
  --output mon-profil.json
```

### Rechercher des offres
```bash
python3 scripts/jobs.py \
  --cookies "li_at=...;JSESSIONID=..." \
  --keywords "Automation Engineer" \
  --location "Remote" \
  --output offres.json
```

### Lire messages
```bash
python3 scripts/messages.py \
  --cookies "li_at=...;JSESSIONID=..." \
  --unread-only \
  --output messages.json
```

## 🛡️ Sécurité

- **Rate limiting** : Max 20 requêtes/heure
- **Délais** : 2-5 secondes entre requêtes
- **Session courte** : Cookies valides ~2-4 heures
- **Pas de stockage** : Cookies jamais sauvegardés

## ⚠️ Avertissements

- Respecter les CGU LinkedIn
- Usage personnel uniquement
- Risque de ban si abus
- Ne pas partager ses cookies
