# Flipkart Product Analytics & Business Intelligence Dashboard

## About the Project

This project is about analysing Flipkart product data to understand product prices, discounts, ratings, categories, and seller performance.

I used Python and Pandas to explore and prepare the data, MySQL to store and analyse it, and SQL to answer business-related questions. The project also includes a Streamlit dashboard to present the analysis in a simple and interactive way.

The main goal is to turn raw product data into useful information that can help us understand product and seller performance.

## Tools and Technologies Used

- **Python** – For data analysis and preprocessing.
- **Pandas** – For working with datasets, cleaning data, and transforming information.
- **Jupyter Notebook** – For exploring the datasets and documenting the analysis.
- **MySQL** – For storing the prepared data.
- **SQL** – For querying the database and analysing product information.
- **Streamlit** – For building the interactive dashboard.
- **Git and GitHub** – For version control and maintaining the project.

## Datasets

The project uses three source datasets:

- **`flipkart_other_products.csv`** – Contains product details such as product name, category, brand, prices, discounts, ratings, reviews, seller name, and stock status.
- **`flipkart_category_catalog.json`** – Contains product catalogue information, including product details, prices, ratings, and category information. The JSON data is converted into a tabular format for analysis.
- **`flipkart_seller_performance.json`** – Contains seller-related information for analysing seller performance.

The datasets are inspected and prepared before being used for further analysis.

## Project Workflow

### 1. Data Understanding

- Loaded the available CSV and JSON files.
- Checked dataset shapes, column names, and data types.
- Explored the available information to understand the data.

### 2. Data Cleaning and Preprocessing

- Checked for missing values and duplicate records.
- Reviewed data types and inconsistent values.
- Prepared the datasets for further analysis.
- Converted the category catalogue JSON into a tabular format.

### 3. MySQL Database

- Set up the MySQL database for the project.
- Prepared the data for loading into database tables.
- Used the database to organise product and seller information.

### 4. SQL Analysis

- Analysed product prices and discounts.
- Explored product categories and brands.
- Examined ratings and review counts.
- Worked on queries related to seller performance and product availability.

### 5. Streamlit Dashboard

- Used Streamlit to present the analysis.
- Organised key metrics and visualisations to make the results easier to understand.
- Worked towards making the product data easier to explore.

## Project Structure

- **`Dataset/`** – Source datasets used in the project.
- **`notebooks/`** – Jupyter notebooks for data understanding and preprocessing.
- **`sql/`** – SQL-related work and database loading notebook.
- **`Visualization/`** – Notebook for data visualisation.
- **`app.py`** – Streamlit application.
- **`requirements.txt`** – Project dependencies.
- **`.gitignore`** – Specifies files and folders that should not be tracked by Git.

## Getting Started

### Requirements

Make sure you have the following installed:

- Python 3
- MySQL Server
- Visual Studio Code or another Python editor
- Git

## What This Project Helps Analyse

- Product pricing and discount patterns.
- Product distribution across categories and brands.
- Customer ratings and review counts.
- Seller-related performance information.
- Product availability and stock status.

The final observations should be based on the results obtained from the actual datasets and SQL queries.

## Current Project Status

The project covers data understanding, preprocessing, MySQL database work, SQL analysis, and data visualisation. The notebooks and application files are maintained in the repository as the project develops.

## Author

**Ritesh Kumar Sahoo**

- GitHub: https://github.com/Riteshksahoo
- Repo: https://github.com/Riteshksahoo/Flipkart_Product_Analytics_Business_Intelligence_Dashboard
