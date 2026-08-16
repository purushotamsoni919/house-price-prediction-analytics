-- SQL Schema for House Price & Real Estate Analytics
CREATE DATABASE IF NOT EXISTS real_estate_db;
USE real_estate_db;

DROP TABLE IF EXISTS property_listings;

CREATE TABLE property_listings (
    property_id VARCHAR(20) PRIMARY KEY,
    sqft INT NOT NULL,
    bedrooms INT NOT NULL,
    bathrooms INT NOT NULL,
    location_tier VARCHAR(50) NOT NULL,
    age_years INT NOT NULL,
    price_usd DECIMAL(12, 2) NOT NULL,
    price_per_sqft DECIMAL(10, 2) NOT NULL
);

CREATE INDEX idx_location_tier ON property_listings(location_tier);
CREATE INDEX idx_price ON property_listings(price_usd);
