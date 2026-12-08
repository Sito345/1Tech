# 1Tech

> **Modern Full-Stack Electronics E-Commerce Platform** — A high-performance online tech store and analytics-driven admin system built with **Django 5.2**, **SQLite**, and **Vanilla JavaScript**.

**1Tech** is a conversion-focused e-commerce platform designed for selling smartphones, laptops, and smart gadgets. Combining a responsive dark/light storefront with a custom Django Admin analytics dashboard, the system delivers fast product discovery, flexible installment calculations, and centralized order & inventory management.

---

### Table of Contents

- [Overview](#overview)
- [Core Capabilities](#core-capabilities)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [URL Routing](#url-routing)
- [Local Setup & Installation](#local-setup--installation)
- [Admin & Store Access](#admin--store-access)
- [Roadmap](#roadmap)

---

## Overview

Modern e-commerce stores require fast filtering, seamless cart persistence, and real-time operational visibility without unnecessary frontend bloat. **1Tech** solves this by pairing clean, modular **Django Templates** and lightweight **Vanilla JS** on the client side with a structured relational backend and a customized **Django Admin** dashboard for tracking revenue, order fulfillment, and cashflow.

---

## Core Capabilities

| Component | Technical & Functional Description |
| :--- | :--- |
| **Storefront & Catalog** | Dynamic category and brand filtering, price range queries (`min_price`, `max_price`), and sorting by price or popularity (`view_count`). |
| **Multi-Angle Product View** | Interactive product gallery (`Old tomon`, `Kamera bloki`, `Yon qirra`, `To'plam`) backed by `ProductImage` relations, live 0% installment calculator (3/6/12/24 months), and customer reviews (`Comment`). |
| **Full-Text Search** | Multi-field search engine using Django `Q` lookups across product titles, descriptions, tags, and brands. |
| **Persistent Cart & Checkout** | Client-side `localStorage` cart drawer synchronized with server-side checkout (`POST`) to generate itemized `Order` and `OrderItem` records. |
| **Analytics Admin Dashboard** | Custom `AdminSite` index template (`templates/admin/index.html`) displaying confirmed vs. pending revenue, 7-day sales bar charts, top-selling/viewed items, and an interactive cashflow ledger. |
| **Content & Lead Management** | Built-in news/blog module (`Post`), customer support inbox (`Contact`), newsletter subscriptions (`Subscribe`), and inline admin media previews. |

---

## Technology Stack

- **Backend:** Python 3.11, Django 5.2
- **Database:** SQLite (`db.sqlite3`)
- **Frontend:** HTML5, CSS3 (Custom Properties, Grid/Flexbox, Dark/Light Theme), Vanilla JavaScript
- **Media & Assets:** Pillow (`ImageField` handling for products, multi-angle galleries, brands, and blog posts)
- **Typography:** Google Fonts (`Inter`, `Unbounded`)

---

## System Architecture

```text
1Tech/
├── app1/
│   ├── migrations/          # Database schema migrations
│   ├── admin.py             # Custom dashboard stats, inline galleries & bulk actions
│   ├── models.py            # Category, Brand, Product, ProductImage, Order, OrderItem, Post, Comment, Contact, Subscribe
│   ├── urls.py              # Application URL routing
│   └── views.py             # Storefront, filtering, search, checkout & review handlers
├── config/
│   ├── settings.py          # Core Django configuration, templates & static/media setup
│   ├── urls.py              # Root URL dispatcher & media serving
│   ├── asgi.py              # ASGI entry point
│   └── wsgi.py              # WSGI entry point
├── templates/
│   ├── admin/
│   │   └── index.html       # Custom analytics & cashflow admin dashboard
│   ├── index.html           # Homepage (hero, flash deals, popular/new products, blog)
│   ├── category.html        # Filterable product catalog
│   ├── search.html          # Search results page
│   ├── view.html            # Product detail, multi-angle gallery & reviews
│   └── contact.html         # Cart checkout & customer inquiry form
├── media/                   # Uploaded product, brand & post images
├── db.sqlite3               # Local SQLite database
├── manage.py                # Django CLI utility
├── requirements.txt         # Project Python dependencies
└── .gitignore               # Git exclusion rules