# 🛍️ Django E-Commerce Backend

> A clean, modular Django e-commerce backend MVP — built with best practices, proper architecture, and ready to extend.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Django](https://img.shields.io/badge/Django-6.0.7-green?logo=django)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite)
![Tests](https://img.shields.io/badge/Tests-20%20passing-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📌 About

This project is a **backend MVP for an e-commerce platform** built with Django. It demonstrates real-world Django patterns including:

- **Modular app structure** — each domain is its own Django app
- **Hierarchical categories** — infinite-depth parent/child categories
- **Product management** — with image uploads, inventory, and status control
- **User profiles** — extending Django's built-in `User` model cleanly
- **Clean JSON API** — filtering, searching, and structured responses
- **Django Admin** — fully configured with image previews and inline relations
- **Environment variable management** — no hardcoded secrets
- **20 automated tests** — model tests and API integration tests

---

## 🗂️ Project Structure

```
Django/
├── apps/
│   ├── accounts/       # User profile model (extends Django's User)
│   ├── categories/     # Hierarchical product categories
│   ├── products/       # Products with images & inventory
│   ├── cart/           # 🔜 Planned: Shopping cart
│   ├── orders/         # 🔜 Planned: Order management
│   ├── payments/       # 🔜 Planned: Payment gateway integration
│   ├── reviews/        # 🔜 Planned: Product reviews & ratings
│   ├── shipping/       # 🔜 Planned: Shipping & delivery
│   └── notifications/  # 🔜 Planned: Notification system
├── config/
│   ├── settings.py     # Django settings (env-var driven)
│   ├── urls.py         # Root URL configuration
│   ├── wsgi.py         # WSGI entry point (production)
│   └── asgi.py         # ASGI entry point (async/WebSocket)
├── fixtures/           # Sample data for development
├── templates/          # Global HTML templates
├── static/             # Static assets (CSS, JS)
├── media/              # User-uploaded files
├── manage.py
├── requirements.txt
└── .env.example        # Environment variable template
```

---

## ✨ Features (MVP)

| Feature | Status |
|---------|--------|
| Product listing with search & filter | ✅ |
| Product detail by slug | ✅ |
| Nested category tree | ✅ |
| Category products listing | ✅ |
| Product image uploads | ✅ |
| User profile extension | ✅ |
| Django Admin (fully configured) | ✅ |
| Auto-slug generation | ✅ |
| 20 automated tests | ✅ |
| Env variable management | ✅ |
| Seed data / fixtures | ✅ |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/django-ecommerce.git
cd django-ecommerce
```

### 2. Create a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and set your values. To generate a new secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Load sample data (optional)

```bash
python manage.py loaddata fixtures/categories.json fixtures/products.json
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Visit:
- API: `http://127.0.0.1:8000/api/products/`
- Admin: `http://127.0.0.1:8000/admin/`

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/products/` | List all active products |
| `GET` | `/api/products/?search=phone` | Search products by name or description |
| `GET` | `/api/products/?category=electronics` | Filter products by category slug |
| `GET` | `/api/products/<slug>/` | Get single product detail |
| `GET` | `/api/categories/` | List all top-level categories with children |
| `GET` | `/api/categories/<slug>/` | Get category detail with its products |

### Example Response — Product List

```json
{
  "count": 8,
  "results": [
    {
      "id": 1,
      "name": "Samsung Galaxy S25",
      "slug": "samsung-galaxy-s25",
      "description": "The latest Samsung flagship...",
      "price": "999.99",
      "stock": 50,
      "is_active": true,
      "category": {
        "id": 4,
        "name": "Smartphones",
        "slug": "smartphones"
      },
      "image": null,
      "created_at": "2026-01-10T10:00:00+00:00"
    }
  ]
}
```

---

## 🧪 Running Tests

```bash
python manage.py test apps.products apps.categories --verbosity=2
```

**20 tests** covering:
- Model slug auto-generation
- `__str__` representations
- Default field values
- API list endpoint (200 OK)
- Active/inactive product filtering
- Search and category filters
- Detail endpoint (200 / 404)
- HTTP method restriction (405)

---

## ⚙️ Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.13 | Language |
| Django | 6.0.7 | Web framework |
| SQLite | Built-in | Database (dev) |
| Pillow | 12.3.0 | Image processing |
| python-dotenv | 1.2.2 | Environment variables |

---

## 🗺️ Roadmap

- [ ] Shopping cart (session-based)
- [ ] Order creation and management
- [ ] Payment gateway integration (Stripe / ZarinPal)
- [ ] Product reviews and ratings
- [ ] Coupon / discount engine
- [ ] Shipping integration
- [ ] JWT-based authentication
- [ ] Django REST Framework migration
- [ ] PostgreSQL support for production
- [ ] Docker + deployment configuration

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 👤 Author

Built by **Reza** — learning Django backend development step by step.

> *"The best way to learn is to build."*
