import streamlit as st
import pandas as pd
import sys
sys.path.append('..')
from db_connection import get_connection

st.set_page_config(page_title="SQL Queries", page_icon="📋", layout="wide")
st.title("📋 SQL Insights & Queries")

engine = get_connection()

queries = {
    "Q1: Average Price by City": """
        SELECT City, ROUND(AVG(Price), 2) AS Avg_Price, COUNT(*) AS Total_Listings
        FROM listings GROUP BY City ORDER BY Avg_Price DESC""",

    "Q2: Avg Price per Sqft by Property Type": """
        SELECT Property_Type, ROUND(AVG(Price / Area_sqft), 2) AS Avg_Price_Per_Sqft
        FROM listings GROUP BY Property_Type ORDER BY Avg_Price_Per_Sqft DESC""",

    "Q3: Furnishing Status Impact on Price": """
        SELECT pa.Furnishing_Status, ROUND(AVG(l.Price), 2) AS Avg_Price, COUNT(*) AS Total
        FROM listings l JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
        GROUP BY pa.Furnishing_Status ORDER BY Avg_Price DESC""",

    "Q4: Metro Distance vs Price": """
        SELECT CASE 
            WHEN pa.Metro_Distance_Km < 2 THEN 'Very Close (<2km)'
            WHEN pa.Metro_Distance_Km BETWEEN 2 AND 5 THEN 'Moderate (2-5km)'
            ELSE 'Far (>5km)' END AS Metro_Proximity,
        ROUND(AVG(l.Price), 2) AS Avg_Price, COUNT(*) AS Total
        FROM listings l JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
        GROUP BY Metro_Proximity ORDER BY Avg_Price DESC""",

    "Q5: Rented vs Non-Rented Pricing": """
        SELECT CASE WHEN pa.Is_Rented = 1 THEN 'Rented' ELSE 'Not Rented' END AS Rental_Status,
        ROUND(AVG(l.Price), 2) AS Avg_Price, COUNT(*) AS Total
        FROM listings l JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
        GROUP BY pa.Is_Rented""",

    "Q6: Parking & Power Backup vs Price": """
        SELECT pa.Parking_Available, pa.Power_Backup, ROUND(AVG(l.Price), 2) AS Avg_Price
        FROM listings l JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
        GROUP BY pa.Parking_Available, pa.Power_Backup""",

    "Q7: Price Bucket Distribution": """
        SELECT CASE 
            WHEN Price < 500000 THEN '< 5L'
            WHEN Price BETWEEN 500000 AND 999999 THEN '5L - 10L'
            WHEN Price BETWEEN 1000000 AND 1999999 THEN '10L - 20L'
            WHEN Price BETWEEN 2000000 AND 2999999 THEN '20L - 30L'
            ELSE '30L+' END AS Price_Bucket,
        COUNT(*) AS Total_Listings
        FROM listings GROUP BY Price_Bucket ORDER BY MIN(Price)""",

    "Q8: Avg Days on Market by City": """
        SELECT l.City, ROUND(AVG(s.Days_On_Market), 2) AS Avg_Days, COUNT(*) AS Total_Sales
        FROM sales s JOIN listings l ON s.Listing_ID = l.Listing_ID
        GROUP BY l.City ORDER BY Avg_Days""",

    "Q9: Fastest Selling Property Types": """
        SELECT l.Property_Type, ROUND(AVG(s.Days_On_Market), 2) AS Avg_Days, COUNT(*) AS Total_Sales
        FROM sales s JOIN listings l ON s.Listing_ID = l.Listing_ID
        GROUP BY l.Property_Type ORDER BY Avg_Days""",

    "Q10: % Properties Sold Above Listing Price": """
        SELECT ROUND(100.0 * SUM(CASE WHEN s.Sale_Price > l.Price THEN 1 ELSE 0 END) / COUNT(*), 2) AS Pct_Sold_Above_List
        FROM sales s JOIN listings l ON s.Listing_ID = l.Listing_ID""",

    "Q11: Monthly Sales Trend": """
        SELECT DATE_FORMAT(Sale_Date, '%%Y-%%m') AS Month,
        COUNT(*) AS Total_Sales, ROUND(SUM(Sale_Price), 2) AS Total_Revenue
        FROM sales GROUP BY Month ORDER BY Month""",

    "Q12: Currently Unsold Properties": """
        SELECT l.Listing_ID, l.City, l.Property_Type, l.Price, l.Listed_Date
        FROM listings l LEFT JOIN sales s ON l.Listing_ID = s.Listing_ID
        WHERE s.Sale_ID IS NULL ORDER BY l.Listed_Date LIMIT 100""",

    "Q13: Top Agents by Sales Count": """
        SELECT a.Agent_ID, a.Name, COUNT(s.Sale_ID) AS Total_Sales
        FROM agents a JOIN listings l ON a.Agent_ID = l.Agent_ID
        JOIN sales s ON l.Listing_ID = s.Listing_ID
        GROUP BY a.Agent_ID, a.Name ORDER BY Total_Sales DESC LIMIT 10""",

    "Q14: Top Agents by Revenue": """
        SELECT a.Agent_ID, a.Name, ROUND(SUM(s.Sale_Price), 2) AS Total_Revenue
        FROM agents a JOIN listings l ON a.Agent_ID = l.Agent_ID
        JOIN sales s ON l.Listing_ID = s.Listing_ID
        GROUP BY a.Agent_ID, a.Name ORDER BY Total_Revenue DESC LIMIT 10""",

    "Q15: Buyer Type Distribution": """
        SELECT Buyer_Type, COUNT(*) AS Total,
        ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM buyers), 2) AS Percentage
        FROM buyers GROUP BY Buyer_Type""",

    "Q16: Payment Mode Distribution": """
        SELECT Payment_Mode, COUNT(*) AS Total_Buyers,
        ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM buyers), 2) AS Percentage
        FROM buyers GROUP BY Payment_Mode ORDER BY Total_Buyers DESC""",
}

selected_query = st.selectbox("🔍 Select a Query", list(queries.keys()))
st.code(queries[selected_query], language="sql")

if st.button("▶️ Run Query"):
    df = pd.read_sql(queries[selected_query], engine)
    st.success(f"✅ {len(df)} rows returned")
    st.dataframe(df, use_container_width=True)