
USE financial_analytics;

-- ======================================
-- 01. BRANDS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.brands (
    brand_id CHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    country_of_origin CHAR(2) NOT NULL
);


-- ======================================
-- 02. REGIONS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.regions (
    region_id CHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    country CHAR(2) NOT NULL
);


-- ======================================
-- 03. SUPPLIERS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.suppliers (
    supplier_id CHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    country CHAR(2) NOT NULL,
    lead_time_days INT NOT NULL,
    contact_email VARCHAR(255) NOT NULL
);


-- ======================================
-- 04. DATE DIMENSION
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.date_dim (
    date_id DATE PRIMARY KEY,
    `date` DATE NOT NULL,
    day_of_week VARCHAR(20) NOT NULL,
    `week` INT NOT NULL,
    `month` INT NOT NULL,
    `quarter` INT NOT NULL,
    `year` INT NOT NULL,
    fiscal_year INT NOT NULL,
    fiscal_quarter INT NOT NULL,
    is_holiday BOOLEAN NOT NULL,
    season VARCHAR(20) NOT NULL,
    event_tag VARCHAR(100)
);


-- ======================================
-- 05. CUSTOMERS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.customers (
    customer_id CHAR(36) PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(30),
    address VARCHAR(255),
    city VARCHAR(100),
    country CHAR(2),
    loyalty_tier VARCHAR(50),
    age_group VARCHAR(20),
    income_level VARCHAR(50),
    marital_status VARCHAR(50),
    created_at DATETIME
);


-- ======================================
-- 06. PROMOTIONS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.promotions (
    promotion_id CHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    `type` VARCHAR(50) NOT NULL,
    `value` DECIMAL(12,2) NOT NULL,
    applies_to VARCHAR(50) NOT NULL,
    applies_to_value CHAR(36),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    description VARCHAR(255) NOT NULL
);


-- ======================================
-- 07. CATEGORIES
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.categories (
    category_id CHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    parent_category_id CHAR(36),

    FOREIGN KEY (parent_category_id)
        REFERENCES financial_analytics.categories(category_id)
);


-- ======================================
-- 08. DISTRICTS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.districts (
    district_id CHAR(36) PRIMARY KEY,
    region_id CHAR(36) NOT NULL,
    name VARCHAR(100) NOT NULL,

    FOREIGN KEY (region_id)
        REFERENCES financial_analytics.regions(region_id)
);


-- ======================================
-- 09. PRODUCTS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.products (
    product_id CHAR(36) PRIMARY KEY,
    sku VARCHAR(50) NOT NULL,
    name VARCHAR(100) NOT NULL,
    category_id CHAR(36) NOT NULL,
    brand_id CHAR(36) NOT NULL,
    supplier_id CHAR(36) NOT NULL,
    color VARCHAR(50),
    size VARCHAR(50),
    unit_price DECIMAL(12,2) NOT NULL,
    cost_unit_price DECIMAL(12,2) NOT NULL,
    launched_at DATE NOT NULL,
    description VARCHAR(255) NOT NULL,

    FOREIGN KEY (category_id)
        REFERENCES financial_analytics.categories(category_id),

    FOREIGN KEY (brand_id)
        REFERENCES financial_analytics.brands(brand_id),

    FOREIGN KEY (supplier_id)
        REFERENCES financial_analytics.suppliers(supplier_id)
);


-- ======================================
-- 10. STORES
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.stores (
    store_id CHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    address VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    country CHAR(2) NOT NULL,
    district_id CHAR(36) NOT NULL,
    store_type VARCHAR(50) NOT NULL,
    opened_at DATE NOT NULL,

    FOREIGN KEY (district_id)
        REFERENCES financial_analytics.districts(district_id)
);


-- ======================================
-- 11. TRANSACTIONS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.transactions (
    partition_date DATE NOT NULL,
    transaction_id CHAR(36) PRIMARY KEY,
    customer_id CHAR(36) NOT NULL,
    store_id CHAR(36) NOT NULL,
    date_id DATE NOT NULL,
    transaction_date DATETIME NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    channel VARCHAR(50) NOT NULL,
    total_amount DECIMAL(12,2) NOT NULL,
    occasion VARCHAR(100) NOT NULL,

    FOREIGN KEY (customer_id)
        REFERENCES financial_analytics.customers(customer_id),

    FOREIGN KEY (store_id)
        REFERENCES financial_analytics.stores(store_id),

    FOREIGN KEY (date_id)
        REFERENCES financial_analytics.date_dim(date_id)
);


-- ======================================
-- 12. ITEMS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.items (
    partition_date DATE NOT NULL,
    item_id CHAR(36) PRIMARY KEY,
    transaction_id CHAR(36) NOT NULL,
    product_id CHAR(36) NOT NULL,
    promotion_id CHAR(36),
    quantity INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    cost_unit_price DECIMAL(12,2) NOT NULL,
    discount_amount DECIMAL(12,2) NOT NULL,
    line_total DECIMAL(12,2) NOT NULL,
    gross_profit DECIMAL(12,2) NOT NULL,

    FOREIGN KEY (transaction_id)
        REFERENCES financial_analytics.transactions(transaction_id),

    FOREIGN KEY (product_id)
        REFERENCES financial_analytics.products(product_id),

    FOREIGN KEY (promotion_id)
        REFERENCES financial_analytics.promotions(promotion_id)
);


-- ======================================
-- 13. RETURNS
-- ======================================

CREATE TABLE IF NOT EXISTS financial_analytics.returns (
    partition_date DATE NOT NULL,
    return_id CHAR(36) PRIMARY KEY,
    transaction_id CHAR(36) NOT NULL,
    item_id CHAR(36) NOT NULL,
    date_id DATE NOT NULL,
    return_date DATE NOT NULL,
    reason_code VARCHAR(50),
    quantity_returned INT NOT NULL,
    refund_amount DECIMAL(12,2) NOT NULL,
    return_note VARCHAR(255) NOT NULL,

    FOREIGN KEY (transaction_id)
        REFERENCES financial_analytics.transactions(transaction_id),

    FOREIGN KEY (item_id)
        REFERENCES financial_analytics.items(item_id),

    FOREIGN KEY (date_id)
        REFERENCES financial_analytics.date_dim(date_id)
);


-- ======================================
-- 14. DATABASE VALIDATION
-- ======================================

-- Check current database

SELECT DATABASE() AS current_database;


-- Show all project tables

SHOW TABLES FROM financial_analytics;


-- Count project tables

SELECT COUNT(*) AS total_tables
FROM information_schema.tables
WHERE table_schema = 'financial_analytics'
    AND table_type = 'BASE TABLE';


-- Count primary keys

SELECT COUNT(*) AS total_primary_keys
FROM information_schema.table_constraints
WHERE constraint_schema = 'financial_analytics'
    AND constraint_type = 'PRIMARY KEY';


-- Count foreign keys

SELECT COUNT(*) AS total_foreign_keys
FROM information_schema.referential_constraints
WHERE constraint_schema = 'financial_analytics';

