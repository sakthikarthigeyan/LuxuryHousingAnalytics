CREATE DATABASE IF NOT EXISTS luxury_db;
USE luxury_db;

CREATE TABLE IF NOT EXISTS luxury_housing_sales (
    Project_ID VARCHAR(50),
    Micro_Market VARCHAR(100),
    Builder VARCHAR(100),
    Ticket_Price_Cr DECIMAL(10,2),
    Configuration VARCHAR(50),
    Possession_Status VARCHAR(50),
    Amenity_Score DECIMAL(5,2),
    Booking_Status VARCHAR(50),
    Purchase_Quarter VARCHAR(10),
    Quarter_Number INT,
    Sales_Channel VARCHAR(50),
    Buyer_Type VARCHAR(50),
    Buyer_Comments TEXT,
    Comment_Sentiment VARCHAR(20),
    Price_per_Sqft DECIMAL(15,2),
    Booking_Flag INT
);