# Flipkart Product Analytics & Business Intelligence Dashboard

## About the Project

This project focuses on analysing Flipkart product data to understand pricing, discounts, customer ratings, product categories, and seller performance. The aim is to turn raw product data into useful business insights through data analysis, SQL queries, and an interactive dashboard.

The project uses Python and Pandas for data cleaning and analysis, MySQL for storing and querying the data, and Streamlit to build a dashboard where the results can be explored through KPIs, charts, filters, and tables.

## Project Objectives

The main objectives of this project are to:

- Understand and analyse the available Flipkart product datasets.
- Clean and preprocess the data before using it for analysis.
- Store the processed data in a MySQL database.
- Use SQL queries to answer business-related questions.
- Analyse product pricing, discounts, ratings, categories, and seller performance.
- Build an interactive Streamlit dashboard with KPIs and visualizations.
- Present the findings in a clear business insights report.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning, transformation, and exploration |
| Jupyter Notebook | Data understanding and preprocessing |
| MySQL | Database storage and querying |
| SQL | Business analysis and data retrieval |
| SQLAlchemy | Connecting Python to MySQL |
| python-dotenv | Managing database configuration |
| Streamlit | Interactive dashboard and visualizations |
| Plotly | Interactive charts, if used in the final dashboard |
| Git and GitHub | Version control and project hosting |

## Datasets

The project currently uses three source files:

**1. `flipkart_other_products.csv`**

Contains product information such as product ID, product name, category, subcategory, brand, retail price, discount price, discount percentage, ratings, number of reviews, seller name, and stock status.

**2. `flipkart_category_catalog.json`**

Contains product catalogue information, including product details, brand, pricing, ratings, URLs, and category information. The JSON data is flattened into a tabular format for analysis.

**3. `flipkart_seller_performance.json`**

Contains seller-related information intended for analysing seller performance.

The datasets are inspected and processed before being used in the database and dashboard. Data quality issues are checked during preprocessing so that the analysis is based on the available data as accurately as possible.

## Project Workflow

The project follows these main steps:

1. **Data Understanding:** Inspect the datasets, examine their columns and data types, and understand the information they contain.
2. **Data Cleaning and Preprocessing:** Handle missing values, check duplicates, correct data types where necessary, and investigate inconsistent values.
3. **Database Setup:** Create the MySQL database and load the prepared data into the appropriate tables.
4. **SQL Analysis:** Write queries to answer business questions about product pricing, discounts, categories, ratings, and sellers.
5. **Streamlit Dashboard:** Present key metrics, charts, filters, and tables in an interactive dashboard.
6. **Business Insights:** Summarise the important findings and explain what they indicate about the product data.

## Getting Started

### Requirements

Install the following software before running the project:

- Python 3
- MySQL Server
- MySQL Workbench or another MySQL client (optional)
- Visual Studio Code
- Git

### 1. Clone the Repository

Replace the repository URL below if the final GitHub repository URL is different.

```bash
git clone https://github.com/Riteshksahoo/Flipkart-Product-Analytics-Business-Intelligence-Dashboard-.git
```

Move into the project directory:

```bash
cd Flipkart_Product_Analytics01
```

### 2. Create a Virtual Environment

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install the Required Libraries

Install the libraries used by the project:

```bash
pip install pandas numpy jupyter sqlalchemy pymysql python-dotenv streamlit plotly
```

If a `requirements.txt` file is maintained in the repository, the dependencies can instead be installed using:

```bash
pip install -r requirements.txt
```

## MySQL Database Configuration

The project uses MySQL to store the prepared product data and execute SQL queries.

Create the database by running the following command in MySQL:

```sql
CREATE DATABASE flipkart_analytics_db;
```

Create a `.env` file in the project directory and add the database configuration:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=----PASSWORD----
DB_NAME=FLIPKART_ANALYTICS_DB
```

## Streamlit Dashboard

Streamlit is used to build the project's interactive dashboard and visualizations.

The dashboard is intended to present information such as:

- Total number of products
- Average product rating
- Average discount percentage
- Product distribution across categories
- Brand-wise product comparisons
- Pricing and discount analysis
- Seller performance comparisons
- Stock status distribution

Charts, tables, and filters will help users explore the data and identify patterns.
Once the Streamlit application is ready, run it using the appropriate application file.

```bash
streamlit run app/streamlit_app.py
```

## SQL Analysis

SQL is used to answer business questions and retrieve information from the MySQL database. The analysis may cover:

- Products with the highest and lowest prices
- Categories with the largest number of products
- Brand-wise product distribution
- Discount comparisons
- Product ratings and review counts
- Seller performance
- Product availability and stock status

The queries and final findings should be based on the actual tables and validated data available in the database.

## Project Documentation

The project documentation explains the datasets, data preparation process, database configuration, SQL analysis, dashboard functionality, and the overall workflow.

It also records relevant data quality checks and explains how the different parts of the project work together.

## Business Insights Report

The business insights report summarises the findings from the analysis. It focuses on pricing patterns, discounts, product categories, customer ratings, and seller performance.

The report will include results supported by the SQL queries and dashboard analysis, along with explanations of what those results mean from a business perspective. Findings will be added after the relevant data has been validated and analysed.

## Data Quality Considerations

Product analytics is only useful when the underlying data is reliable. During preprocessing, the project checks for missing values, duplicate records, incorrect data types, inconsistent prices, and other potential data quality issues.

Where inconsistencies are found, they should be investigated before drawing business conclusions. Original source files are retained separately from processed data so that the preparation steps can be reviewed.

## Security

Database credentials are stored in a local `.env` file rather than being written directly into the source code.

The `.env` file and other sensitive local configuration files should be excluded from version control using `.gitignore`. Only the configuration template, without real credentials, should be shared on GitHub.

## Current Project Status

The project is being developed in stages, beginning with data understanding and preprocessing, followed by database integration, SQL analysis, and the Streamlit dashboard.

Documentation and the business insights report will be updated as the analysis and dashboard are completed.

## Author

**Ritesh Kumar Sahoo**

GitHub: https://github.com/Riteshksahoo

Project Repository: https://github.com/Riteshksahoo/Flipkart_Product_Analytics_Business_Intelligence_Dashboard
