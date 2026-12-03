# Flipkart Product Analytics & Business Intelligence Dashboard

## About the Project

This project focuses on analysing Flipkart product data to understand product pricing, discounts, ratings, categories, brands, and seller performance.

I used Python and Pandas for data understanding and preprocessing, MySQL to store and manage the data, and SQL to perform business-related analysis. The project also includes a Streamlit application for exploring product information and viewing analysis results.

The main objective is to transform raw product data into meaningful information that can help understand product and seller performance.

## Tools and Technologies Used

- **Python** – For data processing and analysis.
- **Pandas** – For exploring, cleaning, and transforming datasets.
- **Jupyter Notebook** – For data understanding, preprocessing, and database-related work.
- **MySQL** – For storing and managing project data.
- **SQL** – For querying and analysing product information.
- **Streamlit** – For the interactive application and data exploration.
- **Git and GitHub** – For version control and project documentation.

## Datasets

The project uses three source datasets:

- **`flipkart_other_products.csv`** – Contains product information such as product name, category, sub-category, brand, retail price, discount price, discount percentage, ratings, review counts, seller name, and stock status.
- **`flipkart_category_catalog.json`** – Contains product catalogue information, including product and category details. The JSON data is converted into a tabular format for analysis.
- **`flipkart_seller_performance.json`** – Contains seller-related information used for examining seller performance.

These datasets are inspected and prepared before being used for further analysis.

## Project Workflow

### 1. Data Understanding

- Loaded and inspected the available CSV and JSON datasets.
- Checked dataset shapes, column names, and data types.
- Explored the data to understand its structure and contents.

### 2. Data Cleaning and Preprocessing

- Checked for missing values and duplicate records.
- Reviewed data types and inconsistent values.
- Prepared the data for further analysis.
- Converted JSON data into tabular formats where required.

### 3. MySQL Database

- Set up the MySQL database for the project.
- Prepared the data for loading into database tables.
- Used MySQL to organise and access the project data.

### 4. SQL Analysis

- Worked with SQL queries to explore product information.
- Analysed prices, discounts, categories, brands, ratings, and review counts.
- Worked on database operations and queries related to product information.
- Explored seller-related information and product availability where supported by the data.

### 5. Data Visualisation

- Used Python-based visualisation to explore patterns in the data.
- Created a dedicated `Visualization/` folder for the visualisation notebook.
- Used charts and visual outputs to make data patterns easier to understand.

### 6. Streamlit Application

- Used Streamlit to build an interface for exploring product information.
- Included product data exploration and database operations implemented in the application.
- Organised the interface to make the available information easier to access.

## Project Screenshots

The `output_screenshots/` and `sql/screenshots/` folders contain screenshots of selected code, outputs, and application screens from the project.

I added these screenshots to provide a quick visual reference for the work completed during the project, especially for reviewers who want to understand the results without opening every notebook.

The screenshots include:

- **Data Understanding:** Selected notebook code and outputs showing the dataset inspection and exploration process.
- **SQL Work:** Screenshots of SQL queries and their corresponding outputs.
- **Database Operations:** Selected screenshots showing CRUD operations and their outputs in the application.
- **Data Explorer:** Screenshots showing the product data exploration interface.
- **Streamlit Dashboard:** A screenshot of the dashboard interface.

These screenshots are supplementary documentation. The original notebooks and application code remain available in their respective project folders.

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
### 4. Configure the MySQL Connection

**Important:** The actual `config.json` file is excluded from Git tracking through `.gitignore` because it contains database credentials. Do not upload your real password or other secrets to this public repository.

Anyone setting up the project should create their own local `config.json` using their own MySQL credentials.

### 5. Run the Streamlit Application

## What This Project Helps Analyse

The project provides a foundation for exploring:

- Product pricing and discount patterns.
- Product distribution across categories and brands.
- Customer ratings and review counts.
- Seller-related performance information.
- Product availability and stock status.

Any conclusions or business recommendations should be based on the actual results obtained from the datasets, database queries, and visualisations.

## Notes and Project Documentation

- The original notebooks are maintained in the `notebooks/`, `sql/`, and `Visualization/` folders.
- Screenshots are included separately to make selected code and outputs easier to review.
- The screenshots document the work performed; they do not replace the original code or notebooks.
- The `.gitignore` file excludes local environment files, Python cache files, and the private `config.json` file.
- Database credentials should be configured locally and must not be committed to GitHub.

## Current Project Status

The repository contains the project datasets, data understanding notebook, SQL and database-loading work, visualisation notebook, Streamlit application, and supporting screenshots.

The project files and documentation are maintained in GitHub to make the workflow and outputs easier to review.

## Author

**Ritesh Kumar Sahoo**

- **GitHub Profile:** https://github.com/Riteshksahoo
- **Project Repository:** https://github.com/Riteshksahoo/Flipkart_Product_Analytics_Business_Intelligence_Dashboard
