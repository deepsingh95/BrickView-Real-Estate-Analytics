CREATE DATABASE brickview;

USE brickview;

CREATE TABLE agents (
    Agent_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(100),
    Phone VARCHAR(30),
    Email VARCHAR(100),
    Commission_Rate DECIMAL(5,2),
    Deals_Closed INT,
    Rating DECIMAL(3,1),
    Experience_Years INT,
    Avg_Closing_Days INT,
    Contact VARCHAR(150)
);

CREATE TABLE listings (
    Listing_ID VARCHAR(10) PRIMARY KEY,
    City VARCHAR(100),
    Property_Type VARCHAR(50),
    Price DECIMAL(15,2),
    Area_sqft DECIMAL(10,2),
    Listed_Date DATE,
    Agent_ID VARCHAR(10),
    Latitude DECIMAL(10,6),
    Longitude DECIMAL(10,6),
    FOREIGN KEY (Agent_ID) REFERENCES agents(Agent_ID)
);

CREATE TABLE property_attributes (
    Attribute_ID INT PRIMARY KEY,
    Listing_ID VARCHAR(10),
    Bedrooms INT,
    Bathrooms INT,
    Floor_Number INT,
    Total_Floors INT,
    Year_Built INT,
    Is_Rented BOOLEAN,
    Tenant_Count INT,
    Furnishing_Status VARCHAR(30),
    Metro_Distance_Km DECIMAL(5,2),
    Parking_Available BOOLEAN,
    Power_Backup BOOLEAN,
    FOREIGN KEY (Listing_ID) REFERENCES listings(Listing_ID)
);

CREATE TABLE sales (
    Sale_ID VARCHAR(10) PRIMARY KEY,
    Listing_ID VARCHAR(10),
    Sale_Price DECIMAL(15,2),
    Sale_Date DATE,
    Days_On_Market INT,
    FOREIGN KEY (Listing_ID) REFERENCES listings(Listing_ID)
);

CREATE TABLE buyers (
    Buyer_ID INT PRIMARY KEY,
    Sale_ID VARCHAR(10),
    Buyer_Type VARCHAR(30),
    Payment_Mode VARCHAR(30),
    Loan_Taken BOOLEAN,
    Loan_Provider VARCHAR(50),
    Loan_Amount DECIMAL(15,2),
    FOREIGN KEY (Sale_ID) REFERENCES sales(Sale_ID)
);

USE brickview;

SELECT 'agents' AS table_name, COUNT(*) AS row_count FROM agents
UNION ALL
SELECT 'listings', COUNT(*) FROM listings
UNION ALL
SELECT 'property_attributes', COUNT(*) FROM property_attributes
UNION ALL
SELECT 'sales', COUNT(*) FROM sales
UNION ALL
SELECT 'buyers', COUNT(*) FROM buyers;


-- Q1: Average listing price by city
SELECT 
    City,
    ROUND(AVG(Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings
GROUP BY City
ORDER BY Avg_Price DESC;


-- Q2: Average price per square foot by property type
SELECT 
    Property_Type,
    ROUND(AVG(Price / Area_sqft), 2) AS Avg_Price_Per_Sqft
FROM listings
GROUP BY Property_Type
ORDER BY Avg_Price_Per_Sqft DESC;

-- Q3: Furnishing status impact on price
SELECT 
    pa.Furnishing_Status,
    ROUND(AVG(l.Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings l
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY pa.Furnishing_Status
ORDER BY Avg_Price DESC;

-- Q4: Do properties closer to metro stations command higher prices?
SELECT 
    CASE 
        WHEN pa.Metro_Distance_Km < 2 THEN 'Very Close (<2km)'
        WHEN pa.Metro_Distance_Km BETWEEN 2 AND 5 THEN 'Moderate (2-5km)'
        ELSE 'Far (>5km)'
    END AS Metro_Proximity,
    ROUND(AVG(l.Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings l
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY Metro_Proximity
ORDER BY Avg_Price DESC;

-- Q5: Are rented properties priced differently from non-rented ones?
SELECT 
    pa.Is_Rented,
    ROUND(AVG(l.Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings l
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY pa.Is_Rented;

SELECT 
    CASE WHEN pa.Is_Rented = 1 THEN 'Rented' ELSE 'Not Rented' END AS Rental_Status,
    ROUND(AVG(l.Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings l
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY pa.Is_Rented;

-- Q6: How do bedrooms and bathrooms affect pricing?
SELECT 
    pa.Bedrooms,
    pa.Bathrooms,
    ROUND(AVG(l.Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings l
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY pa.Bedrooms, pa.Bathrooms
ORDER BY pa.Bedrooms, pa.Bathrooms;

-- Q7: Do properties with parking and power backup sell at higher prices?
SELECT 
    pa.Parking_Available,
    pa.Power_Backup,
    ROUND(AVG(l.Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings l
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY pa.Parking_Available, pa.Power_Backup;

-- Q8: How does year built influence listing price?
SELECT 
    pa.Year_Built,
    ROUND(AVG(l.Price), 2) AS Avg_Price,
    COUNT(*) AS Total_Listings
FROM listings l
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY pa.Year_Built
ORDER BY pa.Year_Built;

-- Q9: How are properties distributed across price buckets?
SELECT 
    CASE 
        WHEN Price < 500000 THEN '< 5L'
        WHEN Price BETWEEN 500000 AND 999999 THEN '5L - 10L'
        WHEN Price BETWEEN 1000000 AND 1999999 THEN '10L - 20L'
        WHEN Price BETWEEN 2000000 AND 2999999 THEN '20L - 30L'
        ELSE '30L+'
    END AS Price_Bucket,
    COUNT(*) AS Total_Listings
FROM listings
GROUP BY Price_Bucket
ORDER BY MIN(Price);

-- Q10: Average days on market by city
SELECT 
    l.City,
    ROUND(AVG(s.Days_On_Market), 2) AS Avg_Days_On_Market,
    COUNT(*) AS Total_Sales
FROM sales s
JOIN listings l ON s.Listing_ID = l.Listing_ID
GROUP BY l.City
ORDER BY Avg_Days_On_Market;

-- Q11: Which property types sell the fastest?
SELECT 
    l.Property_Type,
    ROUND(AVG(s.Days_On_Market), 2) AS Avg_Days_On_Market,
    COUNT(*) AS Total_Sales
FROM sales s
JOIN listings l ON s.Listing_ID = l.Listing_ID
GROUP BY l.Property_Type
ORDER BY Avg_Days_On_Market;

-- Q12: What percentage of properties sold above listing price?
SELECT 
    ROUND(
        100.0 * SUM(CASE WHEN s.Sale_Price > l.Price THEN 1 ELSE 0 END) / COUNT(*), 
        2
    ) AS Pct_Sold_Above_List
FROM sales s
JOIN listings l ON s.Listing_ID = l.Listing_ID;

-- Q13: Sale-to-list price ratio by city
SELECT 
    l.City,
    ROUND(AVG(s.Sale_Price / l.Price), 3) AS Avg_Sale_To_List_Ratio
FROM sales s
JOIN listings l ON s.Listing_ID = l.Listing_ID
GROUP BY l.City
ORDER BY Avg_Sale_To_List_Ratio DESC;

-- Q14: Listings that took more than 90 days to sell
SELECT 
    l.Listing_ID, l.City, l.Property_Type, s.Days_On_Market, s.Sale_Date
FROM sales s
JOIN listings l ON s.Listing_ID = l.Listing_ID
WHERE s.Days_On_Market > 90
ORDER BY s.Days_On_Market DESC;

-- Q15: How does metro distance affect time on market?
SELECT 
    CASE 
        WHEN pa.Metro_Distance_Km < 2 THEN 'Very Close (<2km)'
        WHEN pa.Metro_Distance_Km BETWEEN 2 AND 5 THEN 'Moderate (2-5km)'
        ELSE 'Far (>5km)'
    END AS Metro_Proximity,
    ROUND(AVG(s.Days_On_Market), 2) AS Avg_Days_On_Market,
    COUNT(*) AS Total_Sales
FROM sales s
JOIN listings l ON s.Listing_ID = l.Listing_ID
JOIN property_attributes pa ON l.Listing_ID = pa.Listing_ID
GROUP BY Metro_Proximity
ORDER BY Avg_Days_On_Market;

-- Q16: Monthly sales trend
SELECT 
    DATE_FORMAT(Sale_Date, '%Y-%m') AS Sale_Month,
    COUNT(*) AS Total_Sales,
    ROUND(SUM(Sale_Price), 2) AS Total_Revenue
FROM sales
GROUP BY Sale_Month
ORDER BY Sale_Month;

-- Q17: Which properties are currently unsold?
SELECT 
    l.Listing_ID, l.City, l.Property_Type, l.Price, l.Listed_Date
FROM listings l
LEFT JOIN sales s ON l.Listing_ID = s.Listing_ID
WHERE s.Sale_ID IS NULL
ORDER BY l.Listed_Date;

-- Q18: Which agents have closed the most sales?
SELECT 
    a.Agent_ID, a.Name, COUNT(s.Sale_ID) AS Total_Sales_Closed
FROM agents a
JOIN listings l ON a.Agent_ID = l.Agent_ID
JOIN sales s ON l.Listing_ID = s.Listing_ID
GROUP BY a.Agent_ID, a.Name
ORDER BY Total_Sales_Closed DESC
LIMIT 10;

-- Q19: Top agents by total sales revenue
SELECT 
    a.Agent_ID, a.Name, ROUND(SUM(s.Sale_Price), 2) AS Total_Revenue
FROM agents a
JOIN listings l ON a.Agent_ID = l.Agent_ID
JOIN sales s ON l.Listing_ID = s.Listing_ID
GROUP BY a.Agent_ID, a.Name
ORDER BY Total_Revenue DESC
LIMIT 10;

-- Q20: Which agents close deals fastest? (lowest avg days on market)
SELECT 
    a.Agent_ID, a.Name, ROUND(AVG(s.Days_On_Market), 2) AS Avg_Days_To_Close
FROM agents a
JOIN listings l ON a.Agent_ID = l.Agent_ID
JOIN sales s ON l.Listing_ID = s.Listing_ID
GROUP BY a.Agent_ID, a.Name
HAVING COUNT(s.Sale_ID) >= 3   -- kam se kam 3 sales ho, taaki single-sale outliers na aayein
ORDER BY Avg_Days_To_Close
LIMIT 10;

-- Q21: Does experience correlate with deals closed?
SELECT 
    a.Experience_Years,
    ROUND(AVG(a.Deals_Closed), 2) AS Avg_Deals_Closed,
    COUNT(*) AS Num_Agents
FROM agents a
GROUP BY a.Experience_Years
ORDER BY a.Experience_Years;

-- Q22: Do agents with higher ratings close deals faster?
SELECT 
    CASE 
        WHEN a.Rating >= 4.5 THEN 'High (4.5+)'
        WHEN a.Rating >= 4.0 THEN 'Good (4.0-4.4)'
        ELSE 'Average (<4.0)'
    END AS Rating_Band,
    ROUND(AVG(a.Avg_Closing_Days), 2) AS Avg_Closing_Days,
    COUNT(*) AS Num_Agents
FROM agents a
GROUP BY Rating_Band
ORDER BY Avg_Closing_Days;

-- Q23: Average commission earned by each agent
SELECT 
    a.Agent_ID, a.Name,
    ROUND(SUM(s.Sale_Price * a.Commission_Rate / 100), 2) AS Total_Commission_Earned
FROM agents a
JOIN listings l ON a.Agent_ID = l.Agent_ID
JOIN sales s ON l.Listing_ID = s.Listing_ID
GROUP BY a.Agent_ID, a.Name
ORDER BY Total_Commission_Earned DESC
LIMIT 10;

-- Q24: Which agents currently have the most active (unsold) listings?
SELECT 
    a.Agent_ID, a.Name, COUNT(*) AS Active_Listings
FROM agents a
JOIN listings l ON a.Agent_ID = l.Agent_ID
LEFT JOIN sales s ON l.Listing_ID = s.Listing_ID
WHERE s.Sale_ID IS NULL
GROUP BY a.Agent_ID, a.Name
ORDER BY Active_Listings DESC
LIMIT 10;

-- Q25: What percentage of buyers are investors vs end users?
SELECT 
    Buyer_Type,
    COUNT(*) AS Total_Buyers,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM buyers), 2) AS Percentage
FROM buyers
GROUP BY Buyer_Type;

-- Q26: Which cities have the highest loan uptake rate?
SELECT 
    l.City,
    ROUND(100.0 * SUM(CASE WHEN b.Loan_Taken = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS Loan_Uptake_Pct
FROM buyers b
JOIN sales s ON b.Sale_ID = s.Sale_ID
JOIN listings l ON s.Listing_ID = l.Listing_ID
GROUP BY l.City
ORDER BY Loan_Uptake_Pct DESC;

-- Q27: Average loan amount by buyer type
SELECT 
    Buyer_Type,
    ROUND(AVG(Loan_Amount), 2) AS Avg_Loan_Amount
FROM buyers
WHERE Loan_Taken = 1
GROUP BY Buyer_Type;

-- Q28: Which payment mode is most commonly used?
SELECT 
    Payment_Mode,
    COUNT(*) AS Total_Buyers,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM buyers), 2) AS Percentage
FROM buyers
GROUP BY Payment_Mode
ORDER BY Total_Buyers DESC;

-- Q29: Do loan-backed purchases take longer to close?
SELECT 
    CASE WHEN b.Loan_Taken = 1 THEN 'Loan-Backed' ELSE 'No Loan' END AS Purchase_Type,
    ROUND(AVG(s.Days_On_Market), 2) AS Avg_Days_On_Market,
    COUNT(*) AS Total_Buyers
FROM buyers b
JOIN sales s ON b.Sale_ID = s.Sale_ID
GROUP BY b.Loan_Taken;








