# 🌾 KisanConnect

### A direct farmer-to-buyer marketplace with built-in AI advisory, built with Django

> Farmers grow the food, but middlemen often keep a large share of the price. **KisanConnect** removes that chain: farmers list produce at a price they set, buyers order straight from the source, and data-driven tools help farmers decide **what to grow**, **what to charge**, and **when to sell**.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![Database](https://img.shields.io/badge/Database-SQLite%20%7C%20MySQL%20%7C%20PostgreSQL-4479A1)
![Status](https://img.shields.io/badge/Status-Academic%20Capstone-C98A2B)

---

## 📖 Overview

In many agricultural supply chains, produce passes through several intermediaries before it reaches the buyer, and each one takes a margin. Farmers carry the weather, pest and price risk, yet often have no visibility into fair prices or demand.

KisanConnect is a full-stack web application that models a real two-sided marketplace:

- **Farmers** create listings, set their own prices, and manage incoming orders.
- **Buyers** (retailers, restaurants, wholesalers, households) browse, filter and order directly, then track delivery.
- **An advisory suite** gives farmers price guidance, crop recommendations and a demand outlook.

---

## ✨ Features

### Marketplace
- Role-based accounts (Farmer / Buyer / Admin) on a custom Django `User` model
- Product listings with category, quantity, unit, harvest date, location, organic flag and photo
- Search, category filter, sorting and pagination
- Order placement with live total calculation and automatic stock reduction
- Order lifecycle: `Placed → Confirmed → Dispatched → Delivered` (or `Cancelled`)
- Separate dashboards for farmers (listings and incoming orders) and buyers (order history)

### AI Advisory Suite
| Tool | What it does |
|---|---|
| **Price Prediction** | Suggests a fair price range for a crop by region and season |
| **Crop Advisory** | Ranks recommended crops from soil type, season and rainfall, with expected yield and profit per acre |
| **Demand Forecast** | Shows a six-month demand outlook per crop and region |

> **Note:** the advisory tools currently use lightweight rule-based logic (`advisory/ml_utils.py`) so the project runs with zero setup. Each tool sits behind a plain Python function, so a trained scikit-learn / XGBoost model can replace it without touching the views. See the [roadmap](#-roadmap).

### Website & UI
- 16+ interlinked pages: Home, About, How It Works, For Farmers, For Buyers, Marketplace, Product Detail, three advisory tools, Success Stories, FAQ, Contact, Login, Signup and dashboards
- Custom design system (no UI framework): harvest-gold and leaf-green palette, Fraunces + Karla typography, sticky navigation with dropdown, scrolling price ticker, timelines and responsive layouts
- Django admin panel for users, products, categories and orders
- Demo data seeding command

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django |
| Database | SQLite by default; MySQL or PostgreSQL supported via settings |
| Frontend | Django templates, hand-written CSS, vanilla JavaScript |
| Images | Pillow |
| Advisory logic | Python (rule-based), designed for scikit-learn / XGBoost drop-in |

---

## 🗂 Project Structure

```
kisanconnect/
├── config/          # Project settings and root URLs
├── core/            # Informational pages (home, about, FAQ, contact...)
├── accounts/        # Custom User model, signup/login, role-based dashboards
├── marketplace/     # Category, Product, Order, Review models and views
├── advisory/        # Price prediction, crop advisory, demand forecast
├── templates/       # Shared base layout
├── static/          # CSS design system and JavaScript
├── media/           # Uploaded product images (created at runtime)
├── requirements.txt
└── manage.py
```

### Database Design

```
User ──< Product ──< Order >── User
  │         │
  │         └── Category
  ├── FarmerProfile (1:1)
  └── BuyerProfile  (1:1)

Order ── Review (1:1)
```

---

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/kisanconnect.git
cd kisanconnect

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create the database tables
python manage.py migrate

# 5. Load demo data (categories, users, sample listings)
python manage.py seed_demo_data

# 6. (Optional) Create an admin account
python manage.py createsuperuser

# 7. Run the server
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

### Demo accounts

After running `seed_demo_data`:

| Username | Role | Password |
|---|---|---|
| `ramesh_farmer` | Farmer | `demoPass123!` |
| `lakshmi_farmer` | Farmer | `demoPass123!` |
| `anita_buyer` | Buyer | `demoPass123!` |
| `rohan_buyer` | Buyer | `demoPass123!` |

> These are demo credentials for local testing only.

### Using MySQL or PostgreSQL

SQLite works out of the box. To switch, change the `DATABASES` block in `config/settings.py`, install the driver (`mysqlclient` or `psycopg2-binary`), then run `migrate` again. Your models and views need no changes.

---

## ☁️ Deploying to Render

The repository includes `render.yaml`, `build.sh` and production-ready settings.

1. Push this repository to GitHub.
2. On [Render](https://render.com), choose **New → Blueprint** and select the repository.
3. Render reads `render.yaml`, creates the web service and a PostgreSQL database, and runs `build.sh` (install, collect static files, migrate, optionally seed demo data).
4. To create an admin login, add `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_PASSWORD` and `DJANGO_SUPERUSER_EMAIL` as environment variables, then redeploy.

Environment variables used: `SECRET_KEY`, `DEBUG`, `DATABASE_URL`, `SEED_DEMO_DATA`, `RENDER_EXTERNAL_HOSTNAME` (set automatically by Render).

> **Free-tier notes:** the service sleeps after a period of inactivity, so the first request can be slow. Uploaded product photos are stored on the server's temporary disk and are lost on redeploy; use cloud storage (such as Cloudinary or S3) for permanent images. Check Render's current free-database terms, as free databases may expire.

---

## 🗺 Roadmap

- [ ] Train real models on open data (Agmarknet mandi prices, Kaggle crop recommendation) and replace the rule-based advisory functions
- [ ] REST API with Django REST Framework and JWT authentication
- [ ] Online payments (Razorpay / Stripe test mode)
- [ ] Farmer-buyer messaging and notifications (Celery + Redis)
- [ ] Ratings and verified-seller badges after delivery
- [ ] Docker setup, automated tests (pytest-django) and CI with GitHub Actions
- [ ] Multilingual interface (Hindi and regional languages)

---

## ⚠️ Disclaimer

This is an academic capstone project. Statistics, testimonials and the price ticker shown on the website are **illustrative sample data**, not real market figures. Before any real deployment, set `DEBUG = False`, replace `SECRET_KEY`, and configure `ALLOWED_HOSTS`.

---

## 👤 Author

**Manoj Kumar**
B.Tech, Computer Science & Engineering

📫 Connect with me on [LinkedIn](https://linkedin.com/in/your-profile) · [GitHub](https://github.com/your-username)

---

⭐ If you found this project useful, consider giving it a star.
