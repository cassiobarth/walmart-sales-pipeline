import pandas as pd
import os

# ==============================================================================
# EXTRACTION FUNCTION (Extract)
# ==============================================================================
def extract(store_data, extra_data_path):
    """Reads the sales data and merges it with the extra data."""
    print("Starting Step 1: Data Extraction...")
    extra_df = pd.read_parquet(extra_data_path)
    merged_df = store_data.merge(extra_df, on="index")
    print("Extraction completed successfully!")
    return merged_df

# ==============================================================================
# TRANSFORMATION FUNCTION (Transform)
# ==============================================================================
def transform(raw_data):
    """Cleans, filters, and prepares the sales data for analysis."""
    print("Starting Step 2: Data Transformation...")
    df = raw_data.copy()

    # Fill missing numerical values with the mean (vectorized method)
    numerical_means = df.select_dtypes(include=['number']).mean()
    df.fillna(numerical_means, inplace=True)

    # Convert 'Date' and create the 'Month' column
    df['Date'] = pd.to_datetime(df['Date'], format="%Y-%m-%d")
    df['Month'] = df['Date'].dt.month
    df['Month'] = df['Month'].astype(int)

    # Filter for weekly sales greater than $10,000
    df = df[df['Weekly_Sales'] > 10
