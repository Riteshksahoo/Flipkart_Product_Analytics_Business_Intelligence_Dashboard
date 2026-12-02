import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mysql.connector
import streamlit as st
from dotenv import load_dotenv
from streamlit_option_menu import option_menu

load_dotenv()

st.set_page_config(
    page_title="Flipkart Product Analytics",
    layout="wide"
)
# MySQL Connection Done
mydb = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
mycursor = mydb.cursor()

# Navigation Page
st.sidebar.title("Flipkart Analytics")
selected_page = st.sidebar.radio("Navigation", ["Dashboard", "Data Explorer", "CRUD Operations", "SQL Query Explorer"])

# Dashboard Page

if selected_page == "Dashboard":
    st.title("Flipkart Product Dashboard")

    # Show important numbers
    mycursor.execute("SELECT COUNT(*), AVG(rating), AVG(discount_percentage), COUNT(DISTINCT category) FROM flipkart_products")
    result = mycursor.fetchone()

    total_products = result[0]
    avg_rating = result[1]
    avg_discount = result[2]
    total_categories = result[3]

    # KPIs in 2 rows and 2 columns
    col1, col2 = st.columns(2, gap="large")
    col1.metric("Total Products", total_products)
    col2.metric("Average Rating", round(avg_rating, 2) if avg_rating is not None else 0)

    col3, col4 = st.columns(2, gap="large")
    col3.metric("Average Discount", f"{round(avg_discount, 2) if avg_discount is not None else 0}%")
    col4.metric("Total Categories", total_categories)

    # Products by Category
    mycursor.execute("SELECT category, COUNT(*) AS total_products FROM flipkart_products GROUP BY category ORDER BY total_products DESC")
    result = mycursor.fetchall()
    columns = mycursor.column_names
    category_df = pd.DataFrame(result, columns=columns)
    st.subheader("Products by Category")
    st.bar_chart(category_df, x="category", y="total_products")

    # Stock Status Analysis
    mycursor.execute("SELECT stock_status, COUNT(*) AS total_products FROM flipkart_products GROUP BY stock_status ORDER BY total_products DESC")
    result = mycursor.fetchall()
    columns = mycursor.column_names
    stock_df = pd.DataFrame(result, columns=columns)
    st.subheader("Stock Status Analysis")
    st.bar_chart(stock_df, x="stock_status", y="total_products")

    # Brand Analysis
    mycursor.execute("SELECT brand, COUNT(*) AS total_products FROM flipkart_products WHERE brand IS NOT NULL GROUP BY brand ORDER BY total_products DESC LIMIT 10")
    result = mycursor.fetchall()
    columns = mycursor.column_names
    brand_df = pd.DataFrame(result, columns=columns)
    st.subheader("Top 10 Brands by Number of Products")
    st.bar_chart(brand_df, x="brand", y="total_products")

    # Pricing Analysis
    mycursor.execute("SELECT product_name, discount_price FROM flipkart_products WHERE discount_price IS NOT NULL ORDER BY discount_price DESC LIMIT 10")
    result = mycursor.fetchall()
    columns = mycursor.column_names
    pricing_df = pd.DataFrame(result, columns=columns)
    st.subheader("Top 10 Products by Discounted Price")
    st.bar_chart(pricing_df, x="product_name", y="discount_price")

    # Discount Analysis
    mycursor.execute("SELECT product_name, discount_percentage FROM flipkart_products                                                                                                                                                                                                                                            WHERE discount_percentage IS NOT NULL ORDER BY discount_percentage DESC LIMIT 10")
    result = mycursor.fetchall()
    columns = mycursor.column_names
    discount_df = pd.DataFrame(result, columns=columns)
    st.subheader("Top 10 Products by Discount Percentage")
    st.bar_chart(discount_df, x="product_name", y="discount_percentage")

    # Seller Analysis
    mycursor.execute("SELECT seller_name, COUNT(*) AS total_products FROM flipkart_products WHERE seller_name IS NOT NULL GROUP BY seller_name ORDER BY total_products DESC LIMIT 10")
    result = mycursor.fetchall()
    columns = mycursor.column_names
    seller_df = pd.DataFrame(result, columns=columns)
    st.subheader("Top 10 Sellers by Number of Products")
    st.bar_chart(seller_df, x="seller_name", y="total_products")

    # Key Business Insights
    st.subheader("Key Business Insights")
    mycursor.execute("SELECT category, COUNT(*) AS total_products FROM flipkart_products WHERE category IS NOT NULL GROUP BY category ORDER BY total_products DESC LIMIT 1")
    result = mycursor.fetchone()

    if result is not None:
        st.write(f"Category with the most products: {result[0]} ({result[1]} products)")
    mycursor.execute("SELECT brand, COUNT(*) AS total_products FROM flipkart_products WHERE brand IS NOT NULL GROUP BY brand ORDER BY total_products DESC LIMIT 1")
    result = mycursor.fetchone()
    if result is not None:
        st.write(f"Brand with the most products: {result[0]} ({result[1]} products)")
    mycursor.execute("SELECT seller_name, COUNT(*) AS total_products FROM flipkart_products WHERE seller_name IS NOT NULL GROUP BY seller_name ORDER BY total_products DESC LIMIT 1")
    result = mycursor.fetchone()
    if result is not None:
        st.write(f"Seller with the most products: {result[0]} ({result[1]} products)")
    mycursor.execute("SELECT product_name, rating FROM flipkart_products WHERE rating IS NOT NULL ORDER BY rating DESC, num_reviews DESC LIMIT 1")
    result = mycursor.fetchone()
    if result is not None:
        st.write(f"Highest-rated product (with review count used as a tie-breaker): {result[0]} (Rating: {result[1]})")
    st.write(f"Average product discount across the database: {round(avg_discount, 2) if avg_discount is not None else 0}%")

    # Get product data from MySQL
    mycursor.execute("SELECT * FROM flipkart_products LIMIT 10")
    result = mycursor.fetchall()
    columns = mycursor.column_names
    df = pd.DataFrame(result, columns=columns)

    # Display product data
    st.subheader("Product Details")
    st.dataframe(df)

# Data Explorer Page

elif selected_page == "Data Explorer":
    st.title("Data Explorer")

    # 1. Category Filter
    mycursor.execute("SELECT DISTINCT category FROM flipkart_products WHERE category IS NOT NULL ORDER BY category")
    category_list = ["All Categories"] + [row[0] for row in mycursor.fetchall()]
    selected_category = st.selectbox("Select Category", category_list)

    # 2. Sub-category Filter
    if selected_category == "All Categories":
        mycursor.execute("SELECT DISTINCT sub_category FROM flipkart_products WHERE sub_category IS NOT NULL ORDER BY sub_category")
    else:
        mycursor.execute("SELECT DISTINCT sub_category FROM flipkart_products WHERE category = %s AND sub_category IS NOT NULL ORDER BY sub_category", (selected_category,))
    sub_category_list = ["All Sub-categories"] + [row[0] for row in mycursor.fetchall()]
    selected_sub_category = st.selectbox("Select Sub-category", sub_category_list)

    # 3. Brand Filter
    mycursor.execute("SELECT DISTINCT brand FROM flipkart_products WHERE brand IS NOT NULL ORDER BY brand")
    brand_list = ["All Brands"] + [row[0] for row in mycursor.fetchall()]
    selected_brand = st.selectbox("Select Brand", brand_list)

    # 4. Seller Filter
    mycursor.execute("SELECT DISTINCT seller_name FROM flipkart_products WHERE seller_name IS NOT NULL ORDER BY seller_name")
    seller_list = ["All Sellers"] + [row[0] for row in mycursor.fetchall()]
    selected_seller = st.selectbox("Select Seller", seller_list)

    # 5. Stock Status Filter
    mycursor.execute("SELECT DISTINCT stock_status FROM flipkart_products WHERE stock_status IS NOT NULL ORDER BY stock_status")
    stock_list = ["All Stock Statuses"] + [row[0] for row in mycursor.fetchall()]
    selected_stock = st.selectbox("Select Stock Status", stock_list)

    # 6. Rating Filter
    mycursor.execute("SELECT MIN(rating), MAX(rating) FROM flipkart_products WHERE rating IS NOT NULL")
    rating_min, rating_max = mycursor.fetchone()
    selected_rating = st.slider("Rating Range",min_value=float(rating_min),max_value=float(rating_max),value=(float(rating_min), float(rating_max)),step=0.1)

    # 7. Price Filter
    mycursor.execute("SELECT MIN(discount_price), MAX(discount_price) FROM flipkart_products WHERE discount_price IS NOT NULL")
    price_min, price_max = mycursor.fetchone()
    selected_price = st.slider("Discounted Price Range (₹)",min_value=float(price_min),max_value=float(price_max),value=(float(price_min), float(price_max)))

    # 8. Discount Filter
    mycursor.execute("SELECT MIN(discount_percentage), MAX(discount_percentage) FROM flipkart_products WHERE discount_percentage IS NOT NULL")
    discount_min, discount_max = mycursor.fetchone()
    selected_discount = st.slider("Discount Percentage Range in %",min_value=float(discount_min),max_value=float(discount_max),value=(float(discount_min), float(discount_max)),step=1.0)

    # Build SQL Query
    query = "SELECT * FROM flipkart_products WHERE 1=1"
    values = []

    if selected_category != "All Categories":
        query += " AND category = %s"
        values.append(selected_category)
    if selected_sub_category != "All Sub-categories":
        query += " AND sub_category = %s"
        values.append(selected_sub_category)
    if selected_brand != "All Brands":
        query += " AND brand = %s"
        values.append(selected_brand)
    if selected_seller != "All Sellers":
        query += " AND seller_name = %s"
        values.append(selected_seller)
    if selected_stock != "All Stock Statuses":
        query += " AND stock_status = %s"
        values.append(selected_stock)
    query += " AND rating BETWEEN %s AND %s"
    values.extend(selected_rating)

    query += " AND discount_price BETWEEN %s AND %s"
    values.extend(selected_price)

    query += " AND discount_percentage BETWEEN %s AND %s"
    values.extend(selected_discount)

    query += " LIMIT 100"

    # Get filtered products from MySQL
    mycursor.execute(query, tuple(values))
    result = mycursor.fetchall()
    columns = mycursor.column_names
    df = pd.DataFrame(result, columns=columns)

    # Product Summary
    st.subheader("Product Summary")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Products Found", len(df))
    if df.empty:
        col2.metric("Average Rating", "N/A")
        col3.metric("Average Discount", "N/A")
        col4.metric("Average Price", "N/A")
    else:
        col2.metric("Average Rating", round(df["rating"].mean(), 2))
        col3.metric("Average Discount", str(round(df["discount_percentage"].mean(), 2)) + "%")
        col4.metric("Average Price", "₹" + str(round(df["discount_price"].mean(), 2)))

    # Display Products
    st.subheader("Filtered Product Details")
    st.dataframe(df)

    # Download filtered products as CSV
    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(label="Download Filtered New Data as CSV",data=csv_data,file_name="filtered_flipkart_products.csv",mime="text/csv" )

# CRUD Operations Page

elif selected_page == "CRUD Operations":
    st.title("CRUD Operations")

    # View Products
    st.subheader("View Products")
    mycursor.execute("SELECT * FROM flipkart_products LIMIT 100")
    result = mycursor.fetchall()
    df = pd.DataFrame(result, columns=mycursor.column_names)
    st.dataframe(df)

    # Insert Product
    st.subheader("Insert Product")
    product_id = st.number_input("Product ID", min_value=1, step=1, key="new_id")
    product_name = st.text_input("Product Name", key="new_name")
    category = st.selectbox("Category", ["Electronics", "Fashion", "Sports"], key="new_category")
    sub_category = st.text_input("Sub-category", key="new_sub_category")
    brand = st.text_input("Brand", key="new_brand")
    retail_price = st.number_input("Retail Price", min_value=0.0, key="new_retail")
    discount_price = st.number_input("Discount Price", min_value=0.0, key="new_discount")
    discount_percentage = st.number_input("Discount Percentage", min_value=0.0, max_value=100.0, key="new_percentage")
    discount_amount = st.number_input("Discount Amount", min_value=0.0, key="new_amount")
    price_difference = st.number_input("Price Difference", min_value=0.0, key="new_difference")
    rating = st.number_input("Rating", min_value=0.0, max_value=5.0, key="new_rating")
    num_reviews = st.number_input("Number of Reviews", min_value=0, step=1, key="new_reviews")
    seller_name = st.text_input("Seller Name", key="new_seller")
    stock_status = st.selectbox("Stock Status", ["In Stock", "Limited Stock", "Out of Stock"], key="new_stock")
    rating_category = st.text_input("Rating Category", key="new_rating_category")

    if st.button("Insert Product"):
        if product_name.strip() == "":
            st.error("Please enter a product name.")
        elif retail_price < discount_price:
            st.error("Retail price cannot be lower than discount price.")
        else:
            try:
                mycursor.execute("INSERT INTO flipkart_products (product_id, product_name, category, sub_category, brand, retail_price, discount_price, discount_percentage, discount_amount, price_difference, rating, num_reviews, seller_name, stock_status, rating_category) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", (int(product_id), product_name, category, sub_category, brand, retail_price, discount_price, discount_percentage, discount_amount, price_difference, rating, num_reviews, seller_name, stock_status, rating_category))
                mydb.commit()
                st.success("Product inserted successfully.")
                st.rerun()
            except mysql.connector.Error as error:
                mydb.rollback()
                st.error(f"Insert failed: {error}")

    # Update Product
    st.subheader("Update Product")
    update_id = st.number_input("Enter Product ID to Update", min_value=1, step=1, key="update_id")
    mycursor.execute("SELECT * FROM flipkart_products WHERE product_id = %s", (int(update_id),))
    product = mycursor.fetchone()

    if product is not None:
        st.write("Product Name:", product[1])
        updated_name = st.text_input("New Product Name", value=product[1] or "", key="updated_name")
        updated_rating = st.number_input("New Rating", min_value=0.0, max_value=5.0, value=float(product[10] or 0), key="updated_rating")
        if st.button("Update Product"):
            if updated_name.strip() == "":
                st.error("Product name cannot be empty.")
            else:
                try:
                    mycursor.execute("UPDATE flipkart_products SET product_name = %s, rating = %s WHERE product_id = %s", (updated_name, updated_rating, int(update_id)))
                    mydb.commit()
                    st.success("Product updated successfully.")
                    st.rerun()
                except mysql.connector.Error as error:
                    mydb.rollback()
                    st.error(f"Update failed: {error}")
    else:
        st.info("Enter an existing Product ID to update its name or rating.")

    # Delete Product
    st.subheader("Delete Product")
    delete_id = st.number_input("Enter Product ID to Delete", min_value=1, step=1, key="delete_id")
    confirm_delete = st.checkbox("I confirm that I want to delete this product.", key="delete_confirm")

    if st.button("Delete Product"):
        if not confirm_delete:
            st.warning("Please confirm before deleting.")
        else:
            mycursor.execute("SELECT product_id FROM flipkart_products WHERE product_id = %s", (int(delete_id),))
            product = mycursor.fetchone()
            if product is None:
                st.error("Product ID not found.")
            else:
                try:
                    mycursor.execute("DELETE FROM flipkart_products WHERE product_id = %s", (int(delete_id),))
                    mydb.commit()
                    st.success("Product deleted successfully.")
                    st.rerun()
                except mysql.connector.Error as error:
                    mydb.rollback()
                    st.error(f"Delete failed: {error}")


# SQL Query Explorer Page

elif selected_page == "SQL Query Explorer":
    st.title("SQL Query Explorer")
    st.write("Select a SQL query to view the results from MySQL.")
    selected_query = st.selectbox("Select SQL Query", ["Total Products by Category","Top 10 Brands by Product Count","Average Discount by Category","Top 10 Sellers by Product Count","Top 10 Highest Rated Products","Product Stock Status Analysis"])

    if st.button("Run Query"):
        if selected_query == "Total Products by Category":
            query = "SELECT category, COUNT(*) AS total_products FROM flipkart_products GROUP BY category ORDER BY total_products DESC"
        elif selected_query == "Top 10 Brands by Product Count":
            query = "SELECT brand, COUNT(*) AS total_products FROM flipkart_products WHERE brand IS NOT NULL GROUP BY brand ORDER BY total_products DESC LIMIT 10"
        elif selected_query == "Average Discount by Category":
            query = "SELECT category, ROUND(AVG(discount_percentage), 2) AS average_discount FROM flipkart_products GROUP BY category ORDER BY average_discount DESC"
        elif selected_query == "Top 10 Sellers by Product Count":
            query = "SELECT seller_name, COUNT(*) AS total_products FROM flipkart_products WHERE seller_name IS NOT NULL GROUP BY seller_name ORDER BY total_products DESC LIMIT 10"
        elif selected_query == "Top 10 Highest Rated Products":
            query = "SELECT product_id, product_name, brand, rating, num_reviews FROM flipkart_products WHERE rating IS NOT NULL ORDER BY rating DESC, num_reviews DESC LIMIT 10"
        elif selected_query == "Product Stock Status Analysis":
            query = "SELECT stock_status, COUNT(*) AS total_products FROM flipkart_products GROUP BY stock_status ORDER BY total_products DESC"

        mycursor.execute(query)
        result = mycursor.fetchall()
        columns = mycursor.column_names
        df = pd.DataFrame(result, columns=columns)
        st.subheader("Query Results")
        st.dataframe(df)
        st.write("Total Rows Returned:", len(df))


