
import pandas as pd

# Function to calculate sales statistics
def analyze_sales(df):

    # Calculate total revenue
    df["Revenue"] = df["Quantity"] * df["Price"]

    total_revenue = df["Revenue"].sum()

    # Calculate total quantity sold
    total_quantity = df["Quantity"].sum()

    # Calculate average order value
    average_order_value = df["Revenue"].mean()

    # Find best-selling product
    product_sales = df.groupby("Product")["Quantity"].sum()

    best_selling_product = product_sales.idxmax()

    # Calculate product-wise revenue
    product_revenue = df.groupby("Product")["Revenue"].sum()

    # Calculate region-wise revenue
    region_revenue = df.groupby("Region")["Revenue"].sum()

    # Find missing values
    missing_values = df.isnull().sum().sum()

    # Find duplicate records
    duplicate_records = df.duplicated().sum()

    return {
        "total_revenue": total_revenue,
        "total_quantity": total_quantity,
        "average_order_value": average_order_value,
        "best_selling_product": best_selling_product,
        "product_revenue": product_revenue,
        "region_revenue": region_revenue,
        "missing_values": missing_values,
        "duplicate_records": duplicate_records
    }
