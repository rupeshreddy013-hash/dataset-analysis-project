# Data Analysis Project

## Overview

This project is an end-to-end **data analysis project using Python**. It focuses on data inspection, data cleaning, exploratory data analysis, statistical analysis, sales analysis, correlation analysis, and data visualization.

The project demonstrates the practical use of **Pandas, NumPy, and Matplotlib** to analyze a retail transaction dataset and extract meaningful insights.

## Objectives

- Understand and inspect the structure of the dataset
- Identify missing values and duplicate records
- Clean and preprocess the dataset
- Analyze customer and transaction characteristics
- Analyze sales across product categories
- Compare sales across genders and locations
- Analyze different purchase methods
- Calculate gross sales, discounts, and net sales
- Perform correlation analysis
- Create meaningful data visualizations
- Export the cleaned dataset for further analysis

## Dataset

The dataset contains **55,000 transaction records** and **13 columns**.

### Dataset Columns

| Column | Description |
|---|---|
| `CID` | Customer ID |
| `TID` | Transaction ID |
| `Gender` | Customer gender |
| `Age Group` | Customer age group |
| `Purchase Date` | Date and time of purchase |
| `Product Category` | Purchased product category |
| `Discount Availed` | Whether a discount was availed |
| `Discount Name` | Name of the discount |
| `Discount Amount (INR)` | Discount amount in INR |
| `Gross Amount` | Amount before discount |
| `Net Amount` | Amount after discount |
| `Purchase Method` | Method used for the purchase |
| `Location` | Transaction/customer location |

## Technologies Used

- **Python**
- **Pandas**
- **NumPy**
- **Matplotlib**
- **CSV Dataset**

## Project Workflow

```text
Load Dataset
      ↓
Inspect Dataset
      ↓
Check Missing Values
      ↓
Check Duplicate Records
      ↓
Clean Data
      ↓
Perform Statistical Analysis
      ↓
Analyze Sales
      ↓
Correlation Analysis
      ↓
Data Visualization
      ↓
Export Cleaned Dataset
```

## Data Cleaning

The project performs the following data-cleaning operations:

- Loads the dataset using Pandas
- Checks the first few records
- Checks dataset dimensions
- Examines column names and data types
- Generates descriptive statistics
- Checks missing values
- Checks duplicate records
- Replaces missing values in `Discount Name` with `No Discount`
- Removes duplicate records
- Saves the cleaned dataset as a new CSV file

## Exploratory Data Analysis

The project analyzes the dataset from multiple perspectives.

### Customer Analysis

Customer transactions are analyzed based on:

- Gender
- Age Group
- Location

### Product Category Analysis

Net sales are grouped by **Product Category** to understand the sales contribution of different categories.

### Purchase Method Analysis

The project analyzes transaction counts and net sales according to different purchase methods.

### Location Analysis

Net sales are grouped by location to compare sales performance across different locations.

### Gender Analysis

Net sales are grouped by gender to compare purchasing and sales contributions.

## Sales Analysis

The project calculates:

- Average Gross Amount
- Maximum Gross Amount
- Minimum Gross Amount
- Average Net Amount
- Maximum Net Amount
- Minimum Net Amount
- Total Gross Amount
- Total Discount Amount
- Total Net Amount

## NumPy Analysis

NumPy is used to perform numerical calculations on:

- Gross Amount
- Net Amount

The analysis calculates the **mean, maximum, and minimum** values for these transaction amounts.

## Correlation Analysis

The project calculates correlations between:

- Discount Amount
- Gross Amount
- Net Amount

This helps examine relationships between transaction amounts and discounts.

## Data Visualization

Matplotlib is used to create several visualizations.

### Visualizations Included

1. **Customers by Gender**
   - Bar chart showing customer distribution by gender.

2. **Sales by Product Category**
   - Bar chart showing net sales for each product category.

3. **Purchase Method**
   - Bar chart showing the distribution of purchase methods.

4. **Gross Amount Distribution**
   - Histogram showing the distribution of gross transaction amounts.

5. **Gross Amount vs Net Amount**
   - Scatter plot showing the relationship between gross and net amounts.

## Key Insights

Based on the provided dataset:

- The dataset contains **55,000 transactions**.
- **Electronics** has the highest net sales among the product categories.
- **Mumbai** has the highest net sales among the listed locations.
- **Credit Card** transactions contribute the highest net sales among the purchase methods.
- There are missing values in the `Discount Name` column.
- Missing discount names are replaced with `No Discount`.
- The original dataset contains no duplicate rows.

## Project Structure

```text
dataset-analysis-project/
│
├── main.py
├── project1_df.csv
├── cleaned_project1_df.csv
└── README.md
```

### File Description

| File | Description |
|---|---|
| `main.py` | Python source code for the complete analysis |
| `project1_df.csv` | Original dataset |
| `cleaned_project1_df.csv` | Cleaned dataset generated by the program |
| `README.md` | Project documentation |

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/dataset-analysis-project.git
```

### 2. Open the Project Folder

```bash
cd dataset-analysis-project
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib
```

### 4. Run the Python Program

```bash
python main.py
```

The program will perform the analysis, display the visualizations, and generate the cleaned dataset.

## Output

After running the program, a cleaned dataset will be generated:

```text
cleaned_project1_df.csv
```

The program also displays the analysis results and visualizations in the Python environment.

## Skills Demonstrated

This project demonstrates the following skills:

- Python Programming
- Data Analysis
- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis
- Statistical Analysis
- Data Aggregation
- GroupBy Operations
- Correlation Analysis
- Data Visualization
- Pandas
- NumPy
- Matplotlib
- Business Data Analysis

## Future Improvements

The project can be further improved by:

- Adding time-based sales trend analysis
- Creating interactive dashboards
- Performing customer segmentation
- Analyzing discount effectiveness
- Adding advanced statistical analysis
- Creating additional business KPIs
- Building interactive visualizations using Plotly
- Creating dashboards using Power BI or Tableau
- Automating the generation of analysis reports

## Author

**Rupesh Reddy**

This project was developed as a practical demonstration of Python-based data analysis, exploratory data analysis, and data visualization skills.
