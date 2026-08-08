import streamlit as st
import pandas as pd
import plotly.express as px
import sys
sys.path.append('..')
from db_connection import get_connection

st.set_page_config(page_title="Visualizations", page_icon="📊", layout="wide")
st.title("📊 Visualizations & Analytics")

engine = get_connection()

# --- Chart 1: Average Price by City ---
st.subheader("🏙️ Average Listing Price by City")
df1 = pd.read_sql("""
    SELECT City, ROUND(AVG(Price), 2) AS Avg_Price
    FROM listings GROUP BY City ORDER BY Avg_Price DESC
""", engine)
fig1 = px.bar(df1, x="City", y="Avg_Price", color="City",
              title="Average Price by City", text="Avg_Price")
st.plotly_chart(fig1, use_container_width=True)

# --- Chart 2: Property Type Distribution ---
st.subheader("🏠 Property Type Distribution")
df2 = pd.read_sql("""
    SELECT Property_Type, COUNT(*) AS Total
    FROM listings GROUP BY Property_Type
""", engine)
fig2 = px.pie(df2, names="Property_Type", values="Total",
              title="Property Type Distribution")
st.plotly_chart(fig2, use_container_width=True)

# --- Chart 3: Monthly Sales Trend ---
st.subheader("📈 Monthly Sales Trend")
df3 = pd.read_sql("""
    SELECT DATE_FORMAT(Sale_Date, '%%Y-%%m') AS Month,
           COUNT(*) AS Total_Sales,
           ROUND(SUM(Sale_Price), 2) AS Total_Revenue
    FROM sales GROUP BY Month ORDER BY Month
""", engine)
fig3 = px.line(df3, x="Month", y="Total_Sales",
               title="Monthly Sales Trend", markers=True)
st.plotly_chart(fig3, use_container_width=True)

# --- Chart 4: Price Distribution ---
st.subheader("💰 Price Distribution")
df4 = pd.read_sql("SELECT Price FROM listings", engine)
fig4 = px.histogram(df4, x="Price", nbins=50,
                    title="Price Distribution of Listings")
st.plotly_chart(fig4, use_container_width=True)

# --- Chart 5: Map of Listings ---
st.subheader("🗺️ Property Listings Map")
df5 = pd.read_sql("""
    SELECT Listing_ID, City, Property_Type, Price, Latitude, Longitude
    FROM listings LIMIT 1000
""", engine)
fig5 = px.scatter_mapbox(df5, lat="Latitude", lon="Longitude",
                          color="City", hover_name="Listing_ID",
                          hover_data=["Property_Type", "Price"],
                          zoom=3, title="Property Listings Map")
fig5.update_layout(mapbox_style="open-street-map")
st.plotly_chart(fig5, use_container_width=True)