
-- =========================================
-- FINANCIAL & BUSINESS PERFORMANCE ANALYTICS
-- STEP 2.1: DATABASE CREATION
-- =========================================

CREATE DATABASE IF NOT EXISTS financial_analytics
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Select the database

USE financial_analytics;

-- Verify database

SELECT DATABASE() AS current_database;
