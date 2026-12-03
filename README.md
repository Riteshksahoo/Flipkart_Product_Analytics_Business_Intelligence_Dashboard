# Flipkart Product Analytics & Business Intelligence Dashboard

## About the Project

This project focuses on analysing Flipkart product data to understand product pricing, discounts, ratings, categories, brands, and seller performance.

I used Python and Pandas for data understanding, cleaning, preprocessing and analysis. MySQL to store and manage the data and SQL to perform business-related analysis. I used Seaborn for data visualisation and Streamlit to build an interactive application for exploring product information and viewing analysis results.

The main objective is to transform raw product data into meaningful information that can help understand product and seller performance.

## Tools and Technologies Used

- **Python** – Data processing and analysis.
- **Pandas** – Data exploration, cleaning and transformation.
- **Jupyter Notebook in VS Code** – Data understanding, preprocessing.
- **MySQL** – Storing and managing project data.
- **SQL** – Querying and analysing product information.
- **Seaborn** – Creating statistical charts and visualisations.
- **Streamlit** – Building the interactive dashboard and data exploration application.
- **Visual Studio Code** – Project development and file management.
- **Git and GitHub** – Version control and project documentation.

## Datasets

The project uses three source datasets:

- **`flipkart_other_products.csv`** – Contains product information such as product name, category, sub-category, brand, retail price, discount price, discount percentage, ratings, review counts, seller name and stock status.
- **`flipkart_category_catalog.json`** – Contains product catalogue information, including product and category details. The JSON data is converted into a tabular format for analysis.
- **`flipkart_seller_performance.json`** – Contains seller-related information used for examining seller performance.

The source datasets are inspected and prepared before being used for further analysis.

## Project Workflow and Phase Mapping in VS Code

## Phase 1: Data Understanding

- Loaded and inspected the available CSV and JSON datasets.
- Checked dataset shapes, column names, and data types.
- Explored the data to understand its structure and contents.

**Main file:** `notebooks/data_understanding.ipynb`

## Phase 2: Data Cleaning and Preprocessing

- Checked for missing values and duplicate records.
- Reviewed data types and inconsistent values.
- Prepared the data for further analysis.
- Converted JSON data into tabular formats where required.

**Main file:** `notebooks/data_clean_and_preprocessing.ipynb`

## Phase 3: MySQL Database

- Set up the MySQL database for the project.
- Prepared the data for loading into database tables.
- Used MySQL to organise and access the project data.

**Main file:** `MYSQL WORKBENCH`-- NOT PRESENT IN VSCODE
```
###CREATE DATABASE 

CREATE DATABASE FLIPKART_ANALYTICS_DB;
USE FLIPKART_ANALYTICS_DB;

###CREATE A TABLE --> flipkart_products

CREATE TABLE flipkart_products (
product_id int PRIMARY KEY,
product_name varchar(500),
category varchar(150),
sub_category varchar(150),
brand varchar(150),
retail_price float,
discount_price float,
discount_percentage float,
discount_amount float,
price_difference float,
rating float,
num_reviews int,
seller_name varchar(150),
stock_status varchar(50),
rating_category varchar(50)
);

###CREATE A TABLE --> category_catalog

CREATE TABLE category_catalog(
product_id int 	primary	key,
product_name varchar(270),
brand varchar(150),
retail_price float,
discount_price float,
discount_percentage float,
discount_amount float,
rating float,
review_count int,
product_url text
);

###CREATE A TABLE --> seller_performance

CREATE TABLE seller_performance(
product_id int, 
product_name varchar(250),
rating float,
review_count int,
stock_status varchar(250),
rating_category varchar(250),
seller_name varchar(300)
);

show tables;

### CHECK FOR FLIPKART_PRODUCTS

SELECT COUNT(*) AS total_rows
FROM flipkart_products;
DESCRIBE flipkart_products;
SELECT * FROM flipkart_products
LIMIT 10;

### CHECK FOR CATEGORY_COLUMN

SELECT COUNT(*) AS total_records
FROM category_catalog;
DESCRIBE category_catalog;
SELECT * FROM category_catalog
LIMIT 10;

### CHECK FOR SELLER_PERFORMANCE

SELECT COUNT(*) AS total_records
FROM seller_performance;
DESCRIBE seller_performance;
SELECT * FROM seller_performance
LIMIT 10;

### CHECK FOR NULL VALUES

SELECT SUM(product_id IS NULL) AS null_product_ids, SUM(product_name IS NULL) AS null_product_names, SUM(brand IS NULL) AS null_brands
FROM flipkart_products;

### REVIEW COUNT AS NUM REVIEWS
### CHANGES IN CATEGORY_CATALOG AND SELLER_PERFORMANCE

### CATEGORY_CATALOG

ALTER TABLE category_catalog RENAME COLUMN review_count TO num_reviews;

### SELLER_PERFORMANCE 

ALTER TABLE seller_performance RENAME COLUMN review_count TO num_reviews;

DESCRIBE category_catalog;
DESCRIBE seller_performance;
DESCRIBE flipkart_products;
```

## Phase 4: SQL Analysis

- Used SQL queries to explore product information.
- Analysed prices, discounts, categories, brands, ratings, and review counts.
- Worked on database operations and queries related to product information.
- Explored seller-related information and product availability where supported by the data.

**Main location:** `sql/mysql_data_loading.ipynb`

## Phase 5: Streamlit Application

- Built an interactive application using Streamlit.
- Included product data exploration and database operations implemented in the application.
- Organised the interface to make available information easier to access.
- Added dashboard and data exploration features.

**Main file:** `app.py`

**Note:** Streamlit was used for the interactive dashboard. Power BI was not used to build the dashboard.

## Phase 6: Seaborn Visualisation

- Used Python-based visualisation to explore patterns in the data.
- Created charts to examine product, category, pricing, discount, rating, and seller-related information.
- Used Seaborn visualisations to make data patterns easier to understand.

**Main location:** `Visualization/Data_Visualization.ipynb`

**Note:** Seaborn was used for visualisation instead of Power BI.

## Project Screenshots

The `output_screenshots/` and `sql/screenshots/` folders contain screenshots of selected code, outputs, SQL queries, and application screens from the project.

These screenshots provide a quick visual reference for reviewers. The original notebooks and application code remain available in their respective project folders.

## Getting Started

### Requirements

Make sure you have the following installed:

- Python 3
- MySQL Server
- Visual Studio Code or another Python editor
- Git

### 1. Clone the Repository
### 2. Create and Activate a Virtual Environment
### 3. Install Dependencies
### 4. Configure the MySQL Connection -> 
`config.json`

**Important:** The actual `config.json` file is excluded from Git tracking through `.gitignore` because it contains database credentials. Do not upload your real password or other secrets to this public repository.

Anyone setting up the project should create their own local `config.json` and configure their MySQL connection.

### 5. Run the Streamlit Application
Make sure MySQL is running and the local database configuration is correct before launching the application.

## Notes and Project Documentation

- The data understanding and preprocessing work is documented in `notebooks/`.
- Database loading and SQL-related work is documented in `sql/`.
- Seaborn visualisation work is organised in `Visualization/`.
- The Streamlit application is maintained in `app.py`.
- Supporting screenshots are stored in `output_screenshots/` and `sql/screenshots/`.
- The `.gitignore` file excludes local environment files, Python cache files, and the private `config.json` file.
- Database credentials must be configured locally and must not be committed to GitHub.
- **Visualisation:** Seaborn was used instead of Power BI.
- **Dashboard:** Streamlit was used for the interactive dashboard.

## Current Project Status

The repository contains the source datasets, data understanding notebook, database loading and SQL work, Seaborn visualisation notebook, Streamlit application, supporting screenshots and project documentation.

The project files and documentation are maintained on GitHub to make the workflow and outputs easier to review.

## Author

**Ritesh Kumar Sahoo**

**GitHub Profile:** `https://github.com/Riteshksahoo`

**Project Repository:** `https://github.com/Riteshksahoo/Flipkart_Product_Analytics_Business_Intelligence_Dashboard`
