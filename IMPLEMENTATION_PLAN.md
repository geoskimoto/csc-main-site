# Third Places LLC — Website Implementation Plan

## Overview
Public-facing Django marketing website for Third Places LLC — a boutique club management
software company rooted in the mission of building software for communities, not just profit.

---

## Stack
- Django 5.2 / Python 3.12
- SQLite (no auth/user accounts needed for a marketing site)
- Bootstrap 5 + custom CSS (no JS build pipeline)
- Vanilla JS only
- Gunicorn (for VPS deployment when ready)

---

## Pages

| Page | URL | Purpose |
|------|-----|---------|
| Home | `/` | Hero, problem statement, feature pillars, mission strip, CTA |
| The Platform | `/platform/` | Full feature breakdown |
| Portfolio | `/portfolio/` | CSC case study + live demo link |
| About | `/about/` | Origin story, mission, the "third places" concept |
| Contact | `/contact/` | Form: name, email, club name, message |

---

## Design System

**Color palette:**
- Primary (forest green): `#2D4A3E`
- Accent (warm amber): `#C4873A`
- Background (off-white): `#F8F5F0`
- Surface (white): `#FFFFFF`
- Text (charcoal): `#1C1C1C`
- Muted text: `#6B7280`

**Typography:**
- Headings: Raleway (Google Fonts) — strong, clean, slightly character-ful
- Body: Inter (Google Fonts) — readable, modern

**Feel:** Clean and minimal with warm mountain undertones. Not rugged-outdoorsy.
Professional enough for club boards, approachable enough to feel human.

**Placeholder logo:** SVG text lockup — "Third Places" in forest green, small tagline below.

---

## Content Guide (per page)

### Home (`/`)
**Hero:**
- Headline: "Software Built for Communities, Not Corporations"
- Subheadline: "Third Places builds custom booking and membership management systems
  for private clubs — tailored to how your club actually works."
- CTA: "Get in Touch" → scrolls to contact or `/contact/`

**Problem section:**
- 3 pain points: generic software doesn't fit club culture, large vendors overcharge
  small clubs, no flexibility or personal support

**Feature pillars (4):**
- Member & family management
- Room booking + payments
- Annual subscriptions + invoicing
- Admin tools + financial reporting

**Mission strip:**
- Pull quote on the "third places" concept — community spaces between home and work

**Bottom CTA:** Contact form teaser

---

### The Platform (`/platform/`)
Detailed feature breakdown pulled from CSC feature set:
- Member registration (invitation-only, family accounts)
- Room/bunk booking with cart checkout
- Stripe payment integration (card, wallet, split)
- Annual membership subscriptions
- Admin booking tools + overrides
- Financial dashboards (fiscal year reporting)
- Notification system (in-app + email)
- Configurable system settings

---

### Portfolio (`/portfolio/`)
**Cascade Ski Club case study:**
- Club background (Government Camp, OR — member-run ski lodge)
- What was built (full booking + member management system)
- Key custom features: family profiles, membership-based pricing,
  15-min cart reservations, wallet/refund system, financial dashboard
- Live demo link → `https://csc-booking-test.3rdplaces.io`
- Screenshots placeholder section

---

### About (`/about/`)
- Origin of the name: Ray Oldenburg's concept of "third places" — the social
  environments beyond home (first place) and work (second place) where community
  forms. Ski lodges, clubhouses, gathering places.
- Mission: Build and support communities. Profit is secondary to service.
- We will work with clubs of nearly any size or budget (within reason).
- Social benefit orientation — accessible pricing vs. large vendors like CloudBeds.
- Solo founder background (hydrogeologist + data scientist → club software)

---

### Contact (`/contact/`)
Form fields:
- Name (required)
- Email (required)
- Club name (required)
- Message (required)
- Submit button: "Send Message"

On submit:
- Save ContactMessage to DB
- Send email notification to admin
- Show success message on same page

---

## Django Project Structure

```
third_places_site/          ← project root
├── manage.py
├── requirements.txt
├── .env.example
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/
│   ├── __init__.py
│   ├── models.py           ← ContactMessage
│   ├── forms.py            ← ContactForm
│   ├── views.py            ← index, platform, portfolio, about, contact
│   ├── urls.py
│   └── admin.py
├── templates/
│   ├── base.html           ← navbar, footer, CSS/JS includes
│   └── core/
│       ├── index.html
│       ├── platform.html
│       ├── portfolio.html
│       ├── about.html
│       └── contact.html
└── static/
    ├── css/
    │   └── main.css        ← custom styles on top of Bootstrap
    └── img/
        └── placeholder/    ← hero bg, logo placeholder
```

---

## ContactMessage Model

```python
class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    club_name = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)
```

---

## Deployment Notes (for later)
- Add to VPS as systemd service behind nginx
- Domain: `3rdplaces.io` or `thirdplaces.io` (TBD)
- SSL via Let's Encrypt through CloudPanel
- Static files via nginx `location ^~ /static/` block

---

## Out of Scope (for now)
- Blog / news section
- Member portal or login
- Pricing page
- Animations / JS-heavy interactions
