# 🏠 BrickView: Real Estate Analytics Platform

A full-stack real estate analytics dashboard built with Python, MySQL, and Streamlit.

## 📌 Project Overview
BrickView is a data-driven platform that analyzes property listings, agent performance, sales patterns, and buyer behavior using SQL queries and interactive visualizations.

## 🛠️ Tech Stack
- **Python** — Data cleaning & processing
- **MySQL** — Database storage & SQL analytics
- **Streamlit** — Interactive web dashboard
- **Plotly** — Charts & visualizations
- **SQLAlchemy** — Database connection

## 📁 Project Structure

BrickView/
├── app/
│ ├── Home.py # Main dashboard page
│ ├── db_connection.py # MySQL connection helper
│ └── pages/
│ ├── Filters_Explorer.py # Property filters & search
│ ├── Visualizations.py # Charts & maps
│ ├── CRUD_Operations.py # Database CRUD
│ └── SQL_Queries.py # SQL insights
└── data/
├── listings_final_expanded.json
├── property_attributes_final_expanded.json
├── agents_cleaned.json
├── buyers_cleaned.json
└── sales_cleaned.csv

---

## 🗄️ Database Schema

┌─────────────────┐ ┌──────────────────────┐
│ listings │ │ property_attributes │
├─────────────────┤ ├──────────────────────┤
│ Listing_ID (PK) │────────▶│ Listing_ID (FK) │
│ City │ │ Bedrooms │
│ Property_Type │ │ Bathrooms │
│ Price │ │ Furnishing_Status │
│ Area_sqft │ │ Metro_Distance_Km │
│ Listed_Date │ │ Parking_Available │
│ Agent_ID (FK) │ └──────────────────────┘
└────────┬────────┘
│ ┌──────────────┐
│ │ sales │
│ ├──────────────┤
└─────────────────▶│ Listing_ID │
│ Sale_ID (PK) │◀──┐
│ Sale_Price │ │
│ Sale_Date │ │
│ Days_On_Mkt │ │
└──────────────┘ │
│
┌─────────────┐ ┌──────────────┐ │
│ agents │ │ buyers │ │
├─────────────┤ ├──────────────┤ │
│ Agent_ID(PK)│ │ Buyer_ID(PK) │ │
│ Name │ │ Sale_ID (FK) │──┘
│ Rating │ │ Buyer_Type │
│ Commission │ │ Payment_Mode │
│ Deals_Closed│ │ Loan_Taken │
└─────────────┘ └──────────────┘

### 📊 Dataset Summary

| Table | Rows | Description |
|-------|------|-------------|
| `listings` | 21,200 | Core property data — city, type, price, location |
| `property_attributes` | 21,200 | Bedrooms, bathrooms, furnishing, parking |
| `agents` | 50 | Agent profiles, ratings, commission rates |
| `sales` | 720 | Completed sales with price & market time |
| `buyers` | 20,000 | Buyer types, payment modes, loan details |

---

## 🚀 App Features

### 🏠 Home Dashboard
- Live metrics: Total listings, sales, agents, buyers
- Average listing & sale price
- Platform feature cards with navigation
- Database table overview

### 🔍 Filters & Explorer
- Multi-select filters: City, Property Type, Furnishing
- Price range slider
- Date range picker
- Min bedrooms filter
- **Search Summary Cards** — Total listings, Avg Price, Avg Sqft, Avg Beds
- **Property Cards** — Visual cards for top 12 results
- City-wise & Property-type breakdown tables

### 📊 Visualizations
- 📊 Bar Chart — Average price by city
- 🥧 Pie Chart — Property type distribution
- 📈 Line Chart — Monthly sales trend
- 📉 Histogram — Price distribution
- 🗺️ Interactive Map — Property locations

### 🛠️ CRUD Operations
- **View** records from any table (with search & limit)
- **Add** new records with form inputs
- **Update** records — search by ID → auto-fill fields → save
- **Delete** records with preview & confirmation step

### 📋 SQL Insights (29 Queries)

| Category | Queries |
|----------|---------|
| 🏠 Property & Pricing | Avg price by city, sqft, furnishing, metro distance |
| ⏱️ Sales & Market | Days on market, monthly trends, unsold listings |
| 👤 Agent Performance | Top agents by revenue, speed, commission |
| 🧍 Buyer Behavior | Loan uptake, payment modes, investor vs end-user |

---

## ⚙️ How to Run Locally

### Prerequisites
- Python 3.x
- MySQL 8.0
- Anaconda (recommended)

### Step 1: Clone the Repository
```bash
git clone https://github.com/deepsingh95/BrickView-Real-Estate-Analytics.git
cd BrickView-Real-Estate-Analytics
```

### Step 2: Install Dependencies
```bash
pip install streamlit plotly pandas sqlalchemy pymysql
```

### Step 3: Setup MySQL Database
```sql
CREATE DATABASE brickview;
USE brickview;
-- Run the schema from data/brickviewdatabase.sql
```

### Step 4: Configure Database Connection
Edit `app/db_connection.py`:
```python
username = "root"
password = "your_password"
host = "localhost"
port = 3306
database = "brickview"
```

### Step 5: Run the App
```bash
cd app
python -m streamlit run Home.py
```

Open browser at: **http://localhost:8501**

---

## 📊 Key Insights Discovered

- 🏙️ **New York** has the highest average listing price ($2.49M)
- 🏠 **Houses** sell fastest (avg 58.3 days on market)
- 💰 **49.31%** of properties sell above listing price
- 🤝 **Agent A0042** closed the most deals (25 sales)
- 💳 Payment modes are nearly equally distributed (~25% each)
- 👥 Investor vs End-User split is almost 50-50

---

## 👨‍💻 Author

**Deepak Singh**
- 🎓 Data Science Student — GUVI
- 💼 Project: BrickView Real Estate Analytics Platform
- 🔗 GitHub: [@deepsingh95](https://github.com/deepsingh95)

---

## 📄 License

This project is for educational purposes as part of a Data Science capstone project.

---

⭐ **If you found this project helpful, please give it a star!** ⭐
