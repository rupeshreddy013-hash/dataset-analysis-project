Data Analysis Project
Overview
This project performs an end-to-end exploratory data analysis of a
retail transaction dataset using Python. The analysis covers data
inspection, data cleaning, descriptive statistics, sales analysis,
correlation analysis, and data visualization.

The project demonstrates practical use of Pandas, NumPy, and
Matplotlib to transform transaction data into meaningful business
insights.
Objectives
- Inspect and understand the structure of the dataset.
- Identify missing values and duplicate records.
- Clean the dataset before analysis.
- Analyze customer, product, location, and purchase-method patterns.
- Calculate gross sales, discounts, and net sales.
- Compare sales across product categories, genders, locations, and
  purchase methods.
- Examine relationships between discount amount, gross amount, and net
  amount.
- Create visualizations to communicate the analysis.
- Export the cleaned dataset for further use.
Dataset
The dataset contains 55,000 transaction records and 13 columns.
Main Fields
  Column                    Description
  CID                     Customer identifier
TID                     Transaction identifier
Gender                  Customer gender
Age Group               Customer age group
Purchase Date           Date and time of purchase
Product Category        Purchased product category
Discount Availed        Whether a discount was availed
Discount Name           Name of the discount/campaign
Discount Amount (INR)   Discount amount in INR
Gross Amount            Transaction amount before discount
Net Amount              Transaction amount after discount
Purchase Method         Payment/purchase method
Location                Customer/transaction location
Technologies Used
- Python
- Pandas -- data loading, cleaning, grouping, aggregation, and
  analysis
- NumPy -- numerical calculations
- Matplotlib -- data visualization
- CSV -- dataset format
Project Workflow
Load Dataset
     ↓
Inspect Dataset
     ↓
Check Missing Values & Duplicates
     ↓
Clean Data
     ↓
Perform Statistical Analysis
     ↓
Analyze Sales by Category / Gender / Location / Method
     ↓
Correlation Analysis
     ↓
Create Visualizations
     ↓
Export Cleaned Dataset
Data Cleaning
The Python script:
- Loads the CSV dataset using Pandas.
- Checks the first records, dimensions, columns, data types, and
  descriptive statistics.
- Checks missing values.
- Checks duplicate records.
- Replaces missing values in Discount Name with No Discount.
- Removes duplicate rows.
- Saves the cleaned dataset as cleaned_project1_df.csv.
The source script implements these cleaning steps directly.
fileciteturn0file0L6-L22
Analysis Performed
1. Customer Analysis
Customer transactions are analyzed by:
- Gender
- Age Group
- Location
The script calculates transaction counts and net sales by gender.
fileciteturn0file0L24-L35 fileciteturn0file0L67-L73
2. Product Category Analysis
Net sales are grouped by product category to identify which categories
contribute the most sales. fileciteturn0file0L59-L65
3. Purchase Method Analysis
The project analyzes transaction counts and net sales across different
purchase methods. fileciteturn0file0L31-L32
fileciteturn0file0L83-L89
4. Location Analysis
Net sales are grouped by location to compare sales performance across
different locations. fileciteturn0file0L75-L81
5. Sales & Discount Analysis
The project calculates:
- Average gross amount
- Maximum gross amount
- Minimum gross amount
- Average net amount
- Maximum net amount
- Minimum net amount
- Total gross amount
- Total discount amount
- Total net amount
These calculations use NumPy and Pandas. fileciteturn0file0L37-L57
6. Correlation Analysis
Correlation is calculated between:
- Discount Amount
- Gross Amount
- Net Amount
This helps examine the numerical relationships among the transaction
values. fileciteturn0file0L91-L97
Visualizations
The project creates the following visualizations using Matplotlib:
1. Customers by Gender --- bar chart
2. Sales by Product Category --- bar chart
3. Purchase Method --- bar chart
4. Gross Amount Distribution --- histogram
5. Gross Amount vs Net Amount --- scatter plot
The visualization section is implemented in the Python script.
fileciteturn0file0L99-L140
Key Dataset Insights
Based on the provided dataset:
- 55,000 transactions are present.
- Electronics has the highest net sales among the product
  categories.
- Mumbai has the highest net sales among the listed locations.
- Credit Card transactions contribute the highest net sales among
  purchase methods.
- The dataset contains 27,585 missing Discount Name values.
- There are no duplicate rows in the original dataset.
- The dataset contains transactions across multiple age groups,
  genders, product categories, locations, and payment methods.
These observations are derived from the provided CSV dataset.
Project Structure
dataset-analysis-project/
│
├── main.py.py
├── project1_df.csv
├── cleaned_project1_df.csv
└── README.md
cleaned_project1_df.csv is generated by the Python script after the
analysis is executed.

How to Run
1. Clone the repository
git clone https://github.com/YOUR-USERNAME/dataset-analysis-project.git
2. Open the project directory
cd dataset-analysis-project
3. Install the required libraries
pip install pandas numpy matplotlib
4. Run the Python script
python main.py.py
The script will perform the analysis, display the visualizations, and
generate the cleaned dataset.
Output
After execution, the project generates:
cleaned_project1_df.csv
The cleaned file is exported without the Pandas index.
fileciteturn0file0L143-L149
Skills Demonstrated
- Python Programming
- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Data Aggregation
- GroupBy Analysis
- Correlation Analysis
- Data Visualization
- Pandas
- NumPy
- Matplotlib
- Business-oriented Data Interpretation
Future Improvements
Possible extensions to this project include:
- Adding more advanced statistical analysis.
- Creating interactive dashboards using Power BI, Tableau, or Plotly.
- Adding time-based sales trend analysis.
- Performing customer segmentation.
- Analyzing discount effectiveness in greater depth.
- Adding automated reports and KPI summaries.
- Improving visualization design for portfolio presentation.
Author
Rupesh Reddy

This project was developed as a practical demonstration of Python-based
data analysis and exploratory data analysis skills.
