# Walmart Sales Analysis Pipeline

## Project Overview
This project implements a complete data pipeline to extract, transform, and analyze e-commerce sales data from Walmart. The primary goal is to process raw sales records and create clean, aggregated datasets that help in understanding the impact of public holidays and other factors on weekly sales.

The pipeline is built using Python and the `pandas` library.

## Pipeline Stages
The script automates the following data processing steps:
1.  **Extract:** Merges the main `grocery_sales` data with complementary data (e.g., fuel prices, CPI) from a `.parquet` file.
2.  **Transform:** Cleans the merged data by:
    * Filling missing numerical values using column means.
    * Creating a `Month` column from the `Date`.
    * Filtering for records with `Weekly_Sales` greater than $10,000.
    * Selecting a final set of columns relevant for analysis.
3.  **Aggregate:** Calculates the average weekly sales for each month and stores it in a separate DataFrame.
4.  **Load:** Saves the final cleaned and aggregated DataFrames as `.csv` files.
5.  **Validate:** Checks for the existence of the output files to confirm the pipeline ran successfully.

## Requirements
* Python 3
* Pandas library (`pip install pandas`)
* The `extra_data.parquet` file must be in the same directory as the script.
* A `grocery_sales` pandas DataFrame must be loaded and available in the script's environment.

## How to Run
1.  Place the Python script and the `extra_data.parquet` file in the same folder.
2.  Ensure your environment has the `grocery_sales` DataFrame loaded.
3.  Execute the script from your terminal:
    ```bash
    python your_script_name.py
    ```

## Output Files
The pipeline generates two output files:

1.  **`clean_data.csv`**: Contains the fully cleaned and transformed sales data, ready for detailed analysis or machine learning. The columns are: `Store_ID`, `Month`, `Dept