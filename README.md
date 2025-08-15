# Order Viewer - Flask + FastAPI + MySQL

A lightweight web application to browse and filter e-commerce orders, view details, and display live statistics.

## 📌 Features
- Order list with filtering by:
  - Date range
  - Status (Pending, Processing, Shipped, Cancelled)
  - Min/Max total
- Order details view (line items, quantities, prices)
- Live statistics widget (count & total of filtered orders without full reload)
- **Bonus**: Mark orders as Paid via AJAX

---

## 🛠 Tech Stack
- **Backend**: Flask (HTML views), FastAPI (AJAX/API)
- **Database**: MySQL with SQLAlchemy ORM
- **Frontend**: Bootstrap + Vanilla JS
- **Migrations**: Alembic
- **Language**: Python 3.10+

---

## 🚀 Setup Instructions

### 1. Clone Repository
```bash
git clone git@github.com:yangazukelwa@gmail.com/order-viewer.git
cd order-viewer
