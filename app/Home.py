import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(__file__))
from db_connection import get_connection

st.set_page_config(
    page_title="BrickView Analytics",
    page_icon="🏠",
    layout="wide"
)

st.markdown("""
<style>
    .hero-card {
        background: linear-gradient(135deg, #1a1f2e 0%, #16213e 100%);
        border-radius: 20px;
        padding: 60px 40px;
        text-align: center;
        border: 1px solid #2d3748;
        margin-bottom: 30px;
    }
    .hero-title {
        font-size: 48px;
        font-weight: 800;
        color: #ff6b6b;
        margin-bottom: 15px;
    }
    .hero-subtitle {
        font-size: 18px;
        color: #a0aec0;
        max-width: 700px;
        margin: 0 auto;
    }
    .metric-card {
        background: #1a1f2e;
        border-radius: 15px;
        padding: 20px 10px;
        text-align: center;
        border: 1px solid #2d3748;
    }
    .metric-value {
        font-size: 26px;
        font-weight: 800;
        color: #ff6b6b;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .metric-label {
        font-size: 13px;
        color: #a0aec0;
        margin-top: 5px;
    }
    .metric-icon { font-size: 26px; margin-bottom: 8px; }
    .feature-card {
        background: #1a1f2e;
        border-radius: 15px;
        padding: 25px;
        border: 1px solid #2d3748;
        text-align: center;
        margin-bottom: 10px;
    }
    .feature-title {
        font-size: 18px;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 10px;
    }
    .feature-desc { font-size: 13px; color: #a0aec0; }
    .table-card {
        background: #1a1f2e;
        border-radius: 15px;
        padding: 20px;
        border: 1px solid #2d3748;
        margin-bottom: 5px;
    }
    .table-title {
        font-size: 16px;
        font-weight: 700;
        color: #ffffff;
    }
    .table-desc { font-size: 13px; color: #a0aec0; margin-top: 5px; }
    .badge {
        background: #ff6b6b;
        color: white;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin-left: 10px;
    }
    .section-title {
        font-size: 26px;
        font-weight: 700;
        color: #ff6b6b;
        margin: 30px 0 20px 0;
    }
    div.stButton > button {
        background-color: #ff6b6b !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        width: 100% !important;
        margin-top: 8px !important;
        padding: 8px !important;
    }
    div.stButton > button:hover {
        background-color: #ff4757 !important;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 20px 0;'>
        <div style='font-size: 50px;'>🏠</div>
        <div style='font-size: 24px; font-weight: 800; color: #ff6b6b; margin-top: 10px;'>BrickView</div>
        <div style='font-size: 13px; color: #a0aec0; margin-top: 5px;'>Real Estate Intelligence</div>
    </div>
    <hr style='border-color: #2d3748;'>
    """, unsafe_allow_html=True)

# Get live data
engine = get_connection()
try:
    total_listings = int(pd.read_sql("SELECT COUNT(*) AS cnt FROM listings", engine)["cnt"][0] or 0)
    total_sales = int(pd.read_sql("SELECT COUNT(*) AS cnt FROM sales", engine)["cnt"][0] or 0)
    total_agents = int(pd.read_sql("SELECT COUNT(*) AS cnt FROM agents", engine)["cnt"][0] or 0)
    total_buyers = int(pd.read_sql("SELECT COUNT(*) AS cnt FROM buyers", engine)["cnt"][0] or 0)
    avg_price = float(pd.read_sql("SELECT ROUND(AVG(Price), 0) AS avg FROM listings", engine)["avg"][0] or 0)
    avg_sale = float(pd.read_sql("SELECT ROUND(AVG(Sale_Price), 0) AS avg FROM sales", engine)["avg"][0] or 0)
except Exception as e:
    st.error(f"Database error: {e}")
    total_listings = total_sales = total_agents = total_buyers = 0
    avg_price = avg_sale = 0

# Hero
st.markdown("""
<div class='hero-card'>
    <div style='font-size: 60px;'>🏠</div>
    <div class='hero-title'>BrickView Real Estate</div>
    <div class='hero-subtitle'>
        A comprehensive intelligence platform for property listings,
        sales analytics, agent performance, and buyer insights —
        all powered by live database data.
    </div>
</div>
""", unsafe_allow_html=True)

# Metrics
st.markdown("<div class='section-title'>📊 Platform Overview</div>", unsafe_allow_html=True)
col1, col2, col3, col4, col5, col6 = st.columns(6)

metrics = [
    ("🏘️", "Listings", f"{total_listings:,}"),
    ("💰", "Sales", f"{total_sales:,}"),
    ("👤", "Agents", f"{total_agents:,}"),
    ("🧍", "Buyers", f"{total_buyers:,}"),
    ("💵", "Avg List", f"${avg_price:,.0f}"),
    ("📈", "Avg Sale", f"${avg_sale:,.0f}"),
]

for col, (icon, label, value) in zip(
    [col1, col2, col3, col4, col5, col6], metrics
):
    with col:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-icon'>{icon}</div>
            <div class='metric-value'>{value}</div>
            <div class='metric-label'>{label}</div>
        </div>
        """, unsafe_allow_html=True)

# Features
st.markdown("<div class='section-title'>🚀 Platform Features</div>", unsafe_allow_html=True)
f1, f2, f3, f4 = st.columns(4)

features = [
    ("🔍", "Smart Filters", "Filter listings by city, property type, price, and agent.", "Filters_Explorer.py"),
    ("📊", "Rich Visualizations", "Interactive maps, bar charts, pie charts, and trend lines.", "Visualizations.py"),
    ("🛠️", "Full CRUD", "Create, read, update, and delete records across all tables.", "CRUD_Operations.py"),
    ("📋", "SQL Explorer", "Pre-built analytical queries with instant results.", "SQL_Queries.py"),
]

for col, (icon, title, desc, page) in zip([f1, f2, f3, f4], features):
    with col:
        st.markdown(f"""
        <div class='feature-card'>
            <div style='font-size: 35px; margin-bottom: 10px;'>{icon}</div>
            <div class='feature-title'>{title}</div>
            <div class='feature-desc'>{desc}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"Open {title}", key=f"feat_{title}"):
            st.switch_page(f"pages/{page}")

# Database Tables
st.markdown("<div class='section-title'>🗄️ Database Tables</div>", unsafe_allow_html=True)
t1, t2 = st.columns(2)

tables = [
    ("listings", f"{total_listings:,}", "Core property listings with city, type, price, location, and agent.", "Filters_Explorer.py"),
    ("property_attributes", f"{total_listings:,}", "Bedrooms, bathrooms, furnishing, parking, floor details.", "CRUD_Operations.py"),
    ("agents", f"{total_agents:,}", "Agent contact info: name, phone, email.", "CRUD_Operations.py"),
    ("sales", f"{total_sales:,}", "Sale price, sale date, days on market per listing.", "SQL_Queries.py"),
    ("buyers", f"{total_buyers:,}", "Buyer type, payment mode, loan details.", "CRUD_Operations.py"),
]

for i, (name, rows, desc, page) in enumerate(tables):
    col = t1 if i % 2 == 0 else t2
    with col:
        st.markdown(f"""
        <div class='table-card'>
            <div class='table-title'>
                📄 {name} <span class='badge'>{rows} rows</span>
            </div>
            <div class='table-desc'>{desc}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"View {name}", key=f"tbl_{name}"):
            st.switch_page(f"pages/{page}")

# Footer
st.markdown("""
<hr style='border-color: #2d3748; margin-top: 40px;'>
<div style='text-align: center; color: #a0aec0; font-size: 13px; padding: 10px;'>
    © 2024 BrickView RE Platform
</div>
""", unsafe_allow_html=True)