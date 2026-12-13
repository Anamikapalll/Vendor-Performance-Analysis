# 📊 Vendor Performance Analysis

### An End-to-End Data Analytics Project Using Python, SQL, SQLite & Exploratory Data Analysis

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-SQLite-orange?logo=sqlite)](https://www.sqlite.org/)
[![Pandas](https://img.shields.io/badge/Library-Pandas-150458?logo=pandas)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-blue)](https://matplotlib.org/)
[![Status](https://img.shields.io/badge/Project-Analysis%20Completed%20%7C%20Dashboard%20In%20Progress-yellow)]()

---

## 📌 Project Overview

Vendor Performance Analysis is a data analytics project focused on evaluating vendor performance, purchasing activities, sales performance, inventory management, and product profitability.

The project uses Python, SQL, SQLite, and Exploratory Data Analysis (EDA) to process and analyze multiple datasets and generate meaningful business insights.

The main objective is to understand vendor contribution, identify top-performing brands, analyze purchasing patterns, and explore profitability to support better business decision-making.

## 📑 Table of Contents

1. [Project Overview](#-project-overview)
2. [Business Objectives](#-business-objectives)
3. [Technologies Used](#-technologies-used)
4. [Dataset Description](#-dataset-description)
5. [Project Structure](#-project-structure)
6. [Project Workflow](#-project-workflow)
7. [Exploratory Data Analysis](#-exploratory-data-analysis)
8. [Key Business Insights](#-key-business-insights)
9. [Project Report](#-project-report)
10. [Power BI Dashboard](#-power-bi-dashboard)
11. [How to Run the Project](#-how-to-run-the-project)
12. [Future Improvements](#-future-improvements)
13. [Author](#-author)

---

## 🎯 Business Objectives

The primary objectives of this project are:

- Analyze vendor purchasing and sales performance.
- Identify the top-performing vendors and brands.
- Evaluate vendor contribution to total purchases.
- Analyze opening and closing inventory.
- Explore purchase prices, sales values, and quantities.
- Understand product profitability and profit margins.
- Generate data-driven insights for business decisions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| SQL | Data querying and analysis |
| SQLite | Database management |
| SQLAlchemy | Database connectivity |
| Jupyter Notebook | Exploratory Data Analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Power BI | Interactive dashboard (in progress) |

---

## 📂 Dataset Description

The project uses six CSV datasets containing information about inventory, purchases, sales, pricing, and vendor invoices.

### 1. Begin Inventory
Contains opening inventory information.

**Important Columns:**
- InventoryId
- Store
- City
- Brand
- Description
- Size
- onHand
- Price
- startDate

### 2. End Inventory
Contains closing inventory information.

**Important Columns:**
- InventoryId
- Store
- City
- Brand
- Description
- Size
- onHand
- Price
- endDate

### 3. Purchases
Contains vendor purchase transaction details.

**Important Columns:**
- InventoryId
- Store
- Brand
- VendorNumber
- VendorName
- PONumber
- PODate
- ReceivingDate
- InvoiceDate
- PayDate
- PurchasePrice
- Quantity
- Dollars
- Classification

### 4. Purchase Prices
Contains product pricing and vendor-related information.

**Important Columns:**
- Brand
- Description
- Price
- Size
- Volume
- Classification
- PurchasePrice
- VendorNumber
- VendorName

### 5. Sales
Contains product sales transaction details.

**Important Columns:**
- InventoryId
- Store
- Brand
- Description
- Size
- SalesQuantity
- SalesDollars
- SalesPrice
- SalesDate
- Volume
- Classification
- ExciseTax
- VendorNo
- VendorName

### 6. Vendor Invoice
Contains vendor invoice and payment information.

**Important Columns:**
- VendorNumber
- VendorName
- InvoiceDate
- PONumber
- PODate
- PayDate
- Quantity
- Dollars
- Freight
- Approval

---

## 📁 Project Structure

```text
Vendor-Performance-Analysis/
│
├── data/
│   ├── begin_inventory.csv
│   ├── end_inventory.csv
│   ├── purchase_prices.csv
│   ├── purchases.csv
│   ├── sales.csv
│   ├── vendor_invoice.csv
│   └── inventory.db
│
├── images/
│   ├── EDA charts
│   └── Dashboard screenshots (future)
│
├── logs/
│
├── EDA.ipynb
│
├── ingestion_db.py
│
├── get_vendor_summary.py
│
├── inspect_datasets.py
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

*The structure above describes the main project files. Optional files and the report folder can be added as the repository is finalized.*

---

## 🔄 Project Workflow

### Step 1: Data Ingestion
- Read the CSV datasets using Python.
- Use the database ingestion script.
- Store project data in SQLite.

### Step 2: Data Processing
- Work with structured datasets.
- Prepare data for further analysis.
- Use Pandas and SQLAlchemy for data handling.

### Step 3: Vendor Summary Analysis
- Generate vendor-related summary information.
- Analyze purchase and sales-related metrics.
- Explore vendor contribution.

### Step 4: Exploratory Data Analysis (EDA)
- Analyze numerical distributions.
- Explore sales and purchase patterns.
- Compare vendor and brand performance.
- Examine profit-margin relationships.
- Create visualizations to communicate findings.

### Step 5: Dashboard Development
- Develop an interactive Power BI dashboard.
- Present important business KPIs.
- Combine vendor, sales, purchase, and inventory analysis.

---

## 📈 Exploratory Data Analysis

EDA was performed to understand the distribution of numerical variables and identify patterns in vendor performance, sales, purchases, and profitability.

### 1. Numerical Distribution Analysis

The analysis includes histograms for:

- Purchase Price
- Actual Price
- Volume
- Total Purchase Quantity
- Total Purchase Dollars
- Total Sales Quantity
- Total Sales Dollars
- Total Sales Price
- Total Excise Tax
- Freight Cost
- Gross Profit
- Profit Margin
- Stock Turnover
- Sales-to-Purchase Ratio

### 2. Profit Margin Analysis

A scatter plot was created to explore the relationship between total sales and profit margin, with a target brand highlighted for comparison.

### 3. Top 10 Vendors and Brands by Sales

Bar charts were used to compare the leading vendors and brands based on sales performance.

### 4. Vendor Purchase Contribution Analysis

A Pareto chart and donut chart were created to understand how much the leading vendors contribute to total purchases.

### EDA Visualizations

The combined EDA visualization is available here:

![Vendor Performance EDA Charts](images/Vendor_Performance_EDA_All_Charts_One_Frame.png)

---

## 💡 Key Business Insights

Based on the submitted EDA charts:

### 1. Vendor Purchase Contribution

- The top 10 vendors contribute approximately **65.69%** of total purchases.
- Diageo North America Inc. is the largest contributor at approximately **16.3%**.
- Other vendors collectively contribute approximately **34.31%**.

### 2. Top Performing Brands by Sales

The leading brands shown in the sales analysis include:

| Brand | Sales Value |
|---|---:|
| Jack Daniels No 7 Black | $7.96M |
| Tito's Handmade Vodka | $7.40M |
| Grey Goose Vodka | $7.21M |
| Capt Morgan Spiced Rum | $6.36M |
| Absolut 80 Proof | $6.24M |

### 3. Distribution Analysis

The numerical distribution charts show right-skewed patterns in several purchase, sales, and profitability variables.

This suggests that some observations have considerably larger values than the majority of records.

### 4. Profitability Analysis

The scatter plot explores the relationship between sales and profit margin and highlights a target brand for further investigation.

---

## 📄 Project Report

A detailed project report is included with the analysis, dataset descriptions, EDA visualizations, key findings, recommendations, and project limitations.

**Report:** `report/Vendor_Performance_Analysis_Project_Report.pdf`

---

## 📊 Power BI Dashboard

**Status: In Progress**

The Power BI dashboard will provide an interactive view of vendor and product performance.

Planned dashboard components:

- Total Purchase Value
- Total Sales Value
- Gross Profit
- Profit Margin
- Top 10 Vendors
- Top 10 Brands
- Vendor Purchase Contribution
- Inventory Performance
- Profit Margin Analysis

The completed `.pbix` file and dashboard screenshots will be added to this repository after development and validation.

---

## ⚙️ How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/Anamikapalll/Vendor-Performance-Analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Vendor-Performance-Analysis
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Project

Run the database ingestion script:

```bash
python ingestion_db.py
```

Run the vendor summary script:

```bash
python get_vendor_summary.py
```

Open the EDA notebook:

```bash
jupyter notebook EDA.ipynb
```

*Note: Run the scripts according to their configured input paths and database settings. The exact execution order and required data files should be checked against the source code.*

---

## 🚀 Future Improvements

- Complete an interactive Power BI dashboard.
- Add additional vendor performance KPIs.
- Improve inventory and stock movement analysis.
- Validate vendor sales comparisons.
- Add interactive filters and drill-down functionality.
- Develop more detailed business recommendations.
- Improve automated reporting.

---

## 👩‍💻 Author

**Anamika Pal**

Aspiring Data Analyst | Python | SQL | Power BI | Data Visualization

GitHub: [@Anamikapalll](https://github.com/Anamikapalll)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

**Thank you for visiting my project!**
