import streamlit as st
import pandas as pd
from sqlalchemy import text
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from db_connection import get_connection

st.set_page_config(page_title="Filters & Explorer", page_icon="🔍", layout="wide")

st.markdown("""
<style>
    .metric-card {
        background: #1a1f2e;
        border-radius: 15px;
        padding: 15px 10px;
        text-align: center;
        border: 1px solid #2d3748;
        margin-bottom: 10px;
        min-height: 110px;
    }
    .metric-value {
        font-size: 22px;
        font-weight: 800;
        color: #ff6b6b;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .metric-label {
        font-size: 12px;
        color: #a0aec0;
        margin-top: 5px;
    }
    .section-title {
        font-size: 22px;
        font-weight: 700;
        color: #ff6b6b;
        margin: 25px 0 15px 0;
        padding: 10px 0;
        border-bottom: 2px solid #2d3748;
    }
    .property-card {
        background: #1a1f2e;
        border-radius: 12px;
        padding: 15px;
        border: 1px solid #2d3748;
        margin-bottom: 10px;
        height: 100%;
    }
    .property-id {
        font-size: 15px;
        font-weight: 700;
        color: #ff6b6b;
        margin-bottom: 8px;
    }
    .property-info {
        font-size: 13px;
        color: #a0aec0;
        line-height: 1.8;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔍 Filters & Property Explorer")

engine = get_connection()

# Load filter options
cities = pd.read_sql("SELECT DISTINCT City FROM listings ORDER BY City", engine)
prop_types = pd.read_sql("SELECT DISTINCT Property_Type FROM listings ORDER BY Property_Type", engine)
agents = pd.read_sql("SELECT Agent_ID, Name FROM agents ORDER BY Name", engine)
furnishing = pd.read_sql("SELECT DISTINCT Furnishing_Status FROM property_attributes ORDER BY Furnishing_Status", engine)

# Sidebar Filters
st.sidebar.header("🎛️ Filters")

selected_cities = st.sidebar.multiselect(
    "🏙️ City", cities["City"].tolist(), default=cities["City"].tolist()
)
selected_types = st.sidebar.multiselect(
    "🏠 Property Type", prop_types["Property_Type"].tolist(), default=prop_types["Property_Type"].tolist()
)
price_min, price_max = st.sidebar.slider(
    "💰 Price Range ($)", 0, 5000000, (0, 5000000), step=50000
)
selected_agent = st.sidebar.selectbox(
    "👤 Agent", ["All"] + agents["Name"].tolist()
)
selected_furnishing = st.sidebar.multiselect(
    "🛋️ Furnishing Status", furnishing["Furnishing_Status"].tolist(), default=furnishing["Furnishing_Status"].tolist()
)
date_range = st.sidebar.date_input("📅 Listed Date Range", [])
bedroom_filter = st.sidebar.slider("🛏️ Min Bedrooms", 1, 5, 1)

# Build Query
city_str = ','.join([f"'{c}'" for c in selected_cities]) if selected_cities else "''"
type_str = ','.join([f"'{t}'" for t in selected_types]) if selected_types else "''"
furn_str = ','.join([f"'{f}'" for f in selected_furnishing]) if selected_furnishing else "''"

query = f"""
    SELECT l.Listing_ID, l.City, l.Property_Type, l.Price, l.Area_sqft,
           l.Listed_Date, a.Name AS Agent_Name,
           pa.Bedrooms, pa.Bathrooms, pa.Furnishing_Status,
           pa.Parking_Available, pa.Metro_Distance_Km
    FROM listings l
    JOIN agents a ON l.Agent_ID = a.Agent_ID
    JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
    WHERE l.City IN ({city_str})
    AND l.Property_Type IN ({type_str})
    AND l.Price BETWEEN {price_min} AND {price_max}
    AND pa.Furnishing_Status IN ({furn_str})
    AND pa.Bedrooms >= {bedroom_filter}
"""

if selected_agent != "All":
    query += f" AND a.Name = '{selected_agent}'"
if len(date_range) == 2:
    query += f" AND l.Listed_Date BETWEEN '{date_range[0]}' AND '{date_range[1]}'"

df = pd.read_sql(query, engine)

# Summary Metrics
st.markdown("<div class='section-title'>📊 Search Summary</div>", unsafe_allow_html=True)

avg_price = df["Price"].mean() if len(df) > 0 else 0
avg_sqft = df["Area_sqft"].mean() if len(df) > 0 else 0
avg_beds = df["Bedrooms"].mean() if len(df) > 0 else 0
avg_baths = df["Bathrooms"].mean() if len(df) > 0 else 0
avg_metro = df["Metro_Distance_Km"].mean() if len(df) > 0 else 0

# Format price short (e.g. $2.4M)
def fmt_price(val):
    if val >= 1_000_000:
        return f"${val/1_000_000:.1f}M"
    elif val >= 1_000:
        return f"${val/1_000:.0f}K"
    return f"${val:.0f}"

m1, m2, m3, m4, m5, m6 = st.columns(6)
summary_metrics = [
    ("🏘️", "Total Listings", f"{len(df):,}"),
    ("💰", "Avg Price", fmt_price(avg_price)),
    ("📐", "Avg Sqft", f"{avg_sqft:,.0f}"),
    ("🛏️", "Avg Bedrooms", f"{avg_beds:.1f}"),
    ("🚿", "Avg Bathrooms", f"{avg_baths:.1f}"),
    ("🚇", "Avg Metro Dist", f"{avg_metro:.1f} km"),
]

for col, (icon, label, value) in zip([m1, m2, m3, m4, m5, m6], summary_metrics):
    with col:
        st.markdown(f"""
        <div class='metric-card'>
            <div style='font-size:22px'>{icon}</div>
            <div class='metric-value'>{value}</div>
            <div class='metric-label'>{label}</div>
        </div>
        """, unsafe_allow_html=True)

if len(df) > 0:
    # Price Breakdown by City
    st.markdown("<div class='section-title'>🏙️ Price Breakdown by City</div>", unsafe_allow_html=True)
    city_summary = df.groupby("City").agg(
        Total_Listings=("Listing_ID", "count"),
        Avg_Price=("Price", "mean"),
        Avg_Sqft=("Area_sqft", "mean")
    ).reset_index()
    city_summary["Avg_Price"] = city_summary["Avg_Price"].round(0)
    city_summary["Avg_Sqft"] = city_summary["Avg_Sqft"].round(0)
    st.dataframe(city_summary, use_container_width=True)

    # Property Type Breakdown
    st.markdown("<div class='section-title'>🏠 Property Type Breakdown</div>", unsafe_allow_html=True)
    type_summary = df.groupby("Property_Type").agg(
        Total=("Listing_ID", "count"),
        Avg_Price=("Price", "mean"),
        Avg_Bedrooms=("Bedrooms", "mean")
    ).reset_index()
    type_summary["Avg_Price"] = type_summary["Avg_Price"].round(0)
    type_summary["Avg_Bedrooms"] = type_summary["Avg_Bedrooms"].round(1)
    st.dataframe(type_summary, use_container_width=True)

    # Furnishing Breakdown
    st.markdown("<div class='section-title'>🛋️ Furnishing Status Breakdown</div>", unsafe_allow_html=True)
    furn_summary = df.groupby("Furnishing_Status").agg(
        Total=("Listing_ID", "count"),
        Avg_Price=("Price", "mean")
    ).reset_index()
    furn_summary["Avg_Price"] = furn_summary["Avg_Price"].round(0)
    st.dataframe(furn_summary, use_container_width=True)

    # Property Cards
    st.markdown("<div class='section-title'>🃏 Property Cards (Top 12)</div>", unsafe_allow_html=True)
    top_df = df.head(12).reset_index(drop=True)
    cols = st.columns(3)

    for idx, row in top_df.iterrows():
        col = cols[idx % 3]
        with col:
            parking = "✅" if row["Parking_Available"] else "❌"
            st.markdown(f"""
            <div class='property-card'>
                <div class='property-id'>🏠 {row['Listing_ID']}</div>
                <div class='property-info'>
                    📍 <b>{row['City']}</b> — {row['Property_Type']}<br>
                    💰 <b>{fmt_price(row['Price'])}</b><br>
                    📐 {row['Area_sqft']:,.0f} sqft<br>
                    🛏️ {row['Bedrooms']} Beds &nbsp;|&nbsp; 🚿 {row['Bathrooms']} Baths<br>
                    🛋️ {row['Furnishing_Status']}<br>
                    🚗 Parking: {parking} &nbsp;|&nbsp; 🚇 {row['Metro_Distance_Km']} km<br>
                    👤 {row['Agent_Name']}<br>
                    📅 {str(row['Listed_Date'])[:10]}
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Full Table
    st.markdown("<div class='section-title'>📋 Full Results Table</div>", unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)

else:
    st.warning("⚠️ No listings found. Please adjust your filters.")
    