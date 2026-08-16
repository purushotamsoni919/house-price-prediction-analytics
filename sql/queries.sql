-- Production Analytical SQL Queries for Real Estate Price Analysis

-- Query 1: Location Tier Pricing Overview
SELECT 
    location_tier,
    COUNT(*) AS total_properties,
    ROUND(AVG(price_usd), 2) AS avg_property_price,
    ROUND(AVG(price_per_sqft), 2) AS avg_price_per_sqft,
    MIN(price_usd) AS min_price,
    MAX(price_usd) AS max_price
FROM property_listings
GROUP BY location_tier
ORDER BY avg_property_price DESC;

-- Query 2: Price Trends by Bedroom Count
SELECT 
    bedrooms,
    COUNT(*) AS property_count,
    ROUND(AVG(sqft), 0) AS avg_square_feet,
    ROUND(AVG(price_usd), 2) AS avg_price
FROM property_listings
GROUP BY bedrooms
ORDER BY bedrooms ASC;

-- Query 3: Depreciation & Age Impact Analysis
SELECT 
    CASE 
        WHEN age_years < 5 THEN 'New Construction (<5 yrs)'
        WHEN age_years BETWEEN 5 AND 15 THEN 'Moderate (5-15 yrs)'
        ELSE 'Older Construction (>15 yrs)'
    END AS property_age_category,
    COUNT(*) AS total_units,
    ROUND(AVG(price_per_sqft), 2) AS avg_price_per_sqft
FROM property_listings
GROUP BY property_age_category
ORDER BY avg_price_per_sqft DESC;
